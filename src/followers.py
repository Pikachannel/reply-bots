# -------- Imports --------
import asyncio
from atproto import Client
from typing import Any
import time
from .logging import logger

# -------- Refresh Followers --------
async def refresh_followers(client: Client, followers_set: set, account_did: str, command_manager: Any, user_data: dict, per_page: int = 100) -> None:
    initial_refresh = True
    deletion_events = {}

    # -- Start function
    while True:
        try:
            all_followers = []
            cursor = None

            # -- Loop through all pages
            while True:
                params = {"actor": account_did, "limit": per_page}
                if cursor:
                    params["cursor"] = cursor

                # -- Get the followers page
                response = await asyncio.to_thread(client.app.bsky.graph.get_followers,params=params)
                followers_page = response.followers

                all_followers.extend(followers_page) # Add new followers to the list

                # -- Get the cursor
                next_cursor = getattr(response, "cursor", None)
                if callable(next_cursor):
                    next_cursor = next_cursor()

                if not next_cursor:
                    break # Stop if it's on the last page
                cursor = next_cursor

            # -- Extract all user DIDs
            follower_dids = {f.did for f in all_followers}

            if initial_refresh:
                # -- Delete settings belonging to non-followers
                for did in set(user_data.get(account_did, {})):
                    if did not in follower_dids:
                        success, _ = await command_manager.delete_settings(did, None, account_did)
                        if not success:
                            deletion_events[did] = time.time()

                initial_refresh = False

            else:
                # -- Detect unfollows
                unfollowed = followers_set - follower_dids

                # -- Set settings to be deleted in one hour
                for did in unfollowed:
                    if did not in deletion_events:
                        deletion_events[did] = time.time() + 3600

                asyncio.create_task(delete_settings(deletion_events, account_did, followers_set, command_manager))
                   
            # -- Update follower set
            followers_set.clear()
            followers_set.update(follower_dids)

            logger.info(
                f"[Follower Refresh] {len(followers_set)} followers loaded for {client.profile.handle}"
            )

        except Exception as e:
            logger.error(
                f"[Follower Refresh] Error updating follower list: {type(e).__name__} {e}"
            )


        await asyncio.sleep(300)

# -------- Delete User's Settings --------
async def delete_settings(deletion_events: dict, account_did: str, followers_set: set, command_manager: Any):
    now = time.time()

    for did, deletion_time in list(deletion_events.items()):
        # -- Don't delete if user is following
        if did in followers_set:
            del deletion_events[did]
            continue

        # -- Delete if the it's been an hour
        if now >= deletion_time:
            success, _ = await command_manager.delete_settings(did, None, account_did)
            if success:
                del deletion_events[did]