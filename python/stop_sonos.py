"""
Stop Sonos Playback - Python/SoCo Solution

Requires: pip install soco

Usage:
    python stop_sonos.py                     # Auto-discover and stop all speakers
    python stop_sonos.py --ip 192.168.1.10   # Stop a specific speaker by IP
    python stop_sonos.py --room "Office"     # Stop a specific speaker by room name

To find your speaker's IP:
    Open the Sonos app -> Settings -> System -> tap the speaker
"""

import argparse
import sys

import soco


def stop_by_ip(ip: str) -> None:
    """Stop a specific speaker by IP address."""
    speaker = soco.SoCo(ip)
    print(f"Stopping {speaker.player_name} ({ip})...")
    speaker.stop()
    print(f"  -> Stopped successfully.")


def stop_by_room(room_name: str) -> None:
    """Stop a specific speaker by room name (uses auto-discovery)."""
    speakers = soco.discover()
    if not speakers:
        print("No Sonos speakers found on the network.", file=sys.stderr)
        sys.exit(1)

    for speaker in speakers:
        if speaker.player_name.lower() == room_name.lower():
            print(f"Stopping {speaker.player_name} ({speaker.ip_address})...")
            speaker.stop()
            print(f"  -> Stopped successfully.")
            return

    print(f"Speaker '{room_name}' not found. Available speakers:", file=sys.stderr)
    for s in speakers:
        print(f"  - {s.player_name} ({s.ip_address})", file=sys.stderr)
    sys.exit(1)


def stop_all() -> None:
    """Discover all speakers on the network and stop them."""
    speakers = soco.discover()
    if not speakers:
        print("No Sonos speakers found on the network.", file=sys.stderr)
        sys.exit(1)

    for speaker in speakers:
        try:
            print(f"Stopping {speaker.player_name} ({speaker.ip_address})...")
            speaker.stop()
            print(f"  -> Stopped successfully.")
        except Exception as e:
            print(f"  -> Failed: {e}", file=sys.stderr)

    print("Done.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Stop Sonos speaker playback")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--ip", help="Speaker IP address to stop")
    group.add_argument("--room", help="Speaker room name to stop")
    args = parser.parse_args()

    if args.ip:
        stop_by_ip(args.ip)
    elif args.room:
        stop_by_room(args.room)
    else:
        stop_all()


if __name__ == "__main__":
    main()
