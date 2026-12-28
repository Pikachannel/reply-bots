# -------- Imports --------
from atproto import models
from typing import Any
import asyncio
from .logging import logger
from atproto.exceptions import NetworkError


# -------- DmWorker Class --------
class DmWorker:
    def __init__(self, bots: dict, command_manager: Any, account_dids: list, followers_set: dict, check_interval: int = 300) -> None:
        self.bots = bots
        self.command_manager = command_manager
        self.account_dids = account_dids
        self.followers_set = followers_set
        self.check_interval = check_interval
        self.stop_event = asyncio.Event()
        self.pending_messages = 0
        self.first_check = True
    
    # -------------
    # -- Start the DM Worker
    async def start(self) -> None:
        logger.info("[DM Worker] Starting DM worker")

        # -- Cleanup DM inbox every 24 hours (5 minutes after startup)
        cleanup_threshold = 86400 / self.check_interval
        count = cleanup_threshold - 2

        while not self.stop_event.is_set():
            try:
                await self.check_dms()

                self.first_check = False

                # -- Check if conversations should be cleaned
                count += 1
                if count >= cleanup_threshold:
                    await self.leave_conversations()
                    count = 0

            except Exception as e:
                logger.error(f"[DM Worker] Error: {type(e).__name__} {e}")

            try:
                await asyncio.wait_for(self.stop_event.wait(), timeout=self.check_interval)
            except asyncio.TimeoutError:
                continue

        logger.info("[DM Worker] DM worker stopped.")

    # -------------
    # -- Stop the DM Worker
    async def stop(self) -> None:
        logger.info(f"[DM Worker] Shutting down... waiting for {self.pending_messages} pending messages to finish.")
        self.stop_event.set()

    # -------------
    # -- Fetch converstaions
    async def fetch_conversations(self, dm: Any):
        # -- Try to fetch conversations with max 3 attempts
        attempts = 3

        for attempt in range(attempts):
            try:
                return await asyncio.to_thread(dm.list_convos)
            
            except Exception as e:
                # -- Get status code
                if hasattr(e, "response") and hasattr(e.response, "status_code"):
                    code = e.response.status_code
                else:
                    code = 0
                retryable = code == 429 or code >= 500 or isinstance(e, NetworkError)

                # -- Log error if not retryable
                if not retryable or attempt == attempts - 1:
                    logger.error(f"[DM Worker] An error has occured while fetching conversations: {type(e).__name__} {e}")
                    raise
                else:
                    # -- Retry with delay
                    delay = 2 ** attempt
                    logger.warning(f"[DM Worker] Fetching conversations failed ({type(e).__name__}: {e})... retrying in {delay}s)")

                    await asyncio.sleep(delay)

    # -------------
    # -- Check DMs sent to the bot
    async def check_dms(self) -> None:
        # -- Run through each bot
        for account_did in self.account_dids:
            if self.stop_event.is_set():
                return

            try:
                client = self.bots[account_did]["client"]
                dm_client = client.with_bsky_chat_proxy()
                dm = dm_client.chat.bsky.convo

                convo_list = await self.fetch_conversations(dm)

            except Exception as e:
                logger.error(f"[DM Worker] Error fetching conversations: {type(e).__name__} {e}")
                continue

            for convo in convo_list.convos:
                
                # -- Check if the conversation should be left
                if not self.first_check:
                    is_group_chat = len(convo.members) > 2
                    members = [member.did for member in convo.members if member.did != account_did]

                    if is_group_chat or members[0] not in self.followers_set[account_did]:
                        try:
                            await asyncio.to_thread(dm.leave_convo, models.ChatBskyConvoLeaveConvo.Data(convo_id=convo.id))
                        except Exception as e:
                            logger.error(f"[DM Worker] Error leaving conversation: {type(e).__name__} {e}")
                        continue                        

                if self.stop_event.is_set():
                    return          
                if convo.unread_count == 0:
                    continue

                # -- Get the conversation info
                try:
                    messages_response = await asyncio.to_thread(dm.get_messages, models.ChatBskyConvoGetMessages.Params(convo_id=convo.id, limit=10))

                    messages = messages_response.messages
                    last_bot_message_index = -1
                except Exception as e:
                    logger.error(f"[DM Worker] Error fetching messages: {type(e).__name__} {e}")
                    continue

                try:
                    for i, message in enumerate(messages):
                        sender = getattr(message, "sender", None)

                        if sender is not None and sender.did == account_did:
                            last_bot_message_index = i
                            break

                    # -- Only process messages after the last bot message
                    if last_bot_message_index == -1:
                        unread_messages = messages
                    else:
                        unread_messages = messages[:last_bot_message_index]

                    self.pending_messages = len(unread_messages)


                    # -- Process oldest messages first
                    all_processed = True

                    for message in reversed(unread_messages):
                        try:
                            # -- Ignore system message views
                            sender = getattr(message, "sender", None)
                            if sender is None:
                                continue

                            # -- Ignore messages with no text
                            message_text = getattr(message, "text", None)
                            if not message_text:
                                continue

                            user_did = message.sender.did

                            # -- Ignore messages sent by the bot
                            if user_did == account_did:
                                continue

                            # -- Split the message into a prefix and param
                            parts = message_text.split(maxsplit=1)
                            if not parts:
                                continue

                            command = parts[0].lower()
                            param = parts[1] if len(parts) > 1 else None

                            # -- Map to CommandManager
                            msg_to_send = None
                            facet = None

                            if command == "!nickname":
                                _, msg_to_send = await self.command_manager.update_nickname(user_did, param, account_did)
                            elif command == "!chance":
                                _, msg_to_send = await self.command_manager.chance(user_did, param, account_did)
                            elif command == "!interval":
                                _, msg_to_send = await self.command_manager.interval(user_did, param, account_did)
                            elif command == "!skip":
                                _, msg_to_send = await self.command_manager.skip_posts(user_did, param, account_did)
                            elif command == "!delete":
                                _, msg_to_send = await self.command_manager.delete_settings(user_did, param, account_did)
                            elif command == "!settings":
                                _, msg_to_send = await self.command_manager.view_settings(user_did, account_did)
                            elif command == "!sync":
                                other_dids = [did for did in self.account_dids if did != account_did]
                                _, msg_to_send = await self.command_manager.sync_settings(user_did, param, self.bots, account_did, other_dids)
                            elif command == "!language":
                                _, msg_to_send = await self.command_manager.language(user_did, param, account_did)
                            elif command == "!help":
                                _, msg_to_send, facet = await self.command_manager.help(user_did, account_did)
                            else:
                                continue

                            # -- Send response
                            if msg_to_send:
                                message_input = models.ChatBskyConvoDefs.MessageInput(
                                    text=msg_to_send,
                                    facets=[facet] if facet else None
                                )

                                await asyncio.to_thread(
                                    dm.send_message,
                                    models.ChatBskyConvoSendMessage.Data(
                                        convo_id=convo.id,
                                        message=message_input
                                    )
                                )
                            
                        except Exception as e:
                            all_processed = False
                            logger.error(f"[DM Worker] An error occurred while processing a message: {type(e).__name__} {e}")
                        finally:
                            self.pending_messages -= 1

                    if all_processed:
                        await asyncio.to_thread(dm.update_read, models.ChatBskyConvoUpdateRead.Data(convo_id=convo.id))
                    
                except Exception as e:
                    logger.error(f"[DM Worker] Unexpected conversation processing error: {type(e).__name__} {e}")

    # -------------
    # -- Leave DM conversations of users who aren't following
    async def leave_conversations(self) -> None:
        if self.first_check:
            return

        logger.info("[DM Worker] Clearing conversations...")

        # -- Run for each bot
        for account_did in self.account_dids:
            if self.stop_event.is_set():
                return
            followers = self.followers_set.get(account_did)
            if not followers:
                continue  

            try:
                client = self.bots[account_did]["client"]
                dm = client.with_bsky_chat_proxy().chat.bsky.convo
                cursor = None

                # -- Loop through all conversations
                while True:
                    if self.stop_event.is_set():
                        return

                    params = models.ChatBskyConvoListConvos.Params(limit=100, cursor=cursor)
                    response = await asyncio.to_thread(dm.list_convos, params)

                    for convo in response.convos:
                        is_group_chat = len(convo.members) > 2
                        members = [m.did for m in convo.members if m.did != account_did]

                        # -- Leave conversation
                        if is_group_chat or not members or members[0] not in followers:
                            try:
                                await asyncio.to_thread(dm.leave_convo, models.ChatBskyConvoLeaveConvo.Data(convo_id=convo.id))
                            except Exception as e:
                                logger.error(f"[DM Worker] Failed to leave convo {convo.id}: {type(e).__name__} {e}")

                    cursor = response.cursor
                    if not cursor:
                        break

            except Exception as e:
                logger.error(f"[DM Worker] Cleanup error for {account_did}: {type(e).__name__} {e}")
