"""Back up a quiescent data root to a new destination using rsync."""
import argparse
import subprocess
from pathlib import Path
from ingestion.config import config

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--confirm-stopped', action='store_true', help='Confirm all data writers and PostgreSQL are stopped')
    args = parser.parse_args()
    source = config.data_root.resolve()
    dest = args.destination.resolve()
    if not source.is_dir():
        parser.error('data root does not exist')
    if dest == source or source in dest.parents or dest in source.parents:
        parser.error('destination must be outside the source tree')
    if dest.exists():
        parser.error('use a new destination to avoid overwriting backups')
    if not args.dry_run and not args.confirm_stopped:
        parser.error('stop all writers before backup and pass --confirm-stopped')
    if not dest.parent.is_dir():
        parser.error('destination parent must exist')
    command = ['rsync', '-a', '--exclude=.rsync-partial/', '--exclude=cache/', '--exclude=staging/']
    if args.dry_run:
        command.append('--dry-run')
    subprocess.run([*command, '--', str(source) + '/', str(dest) + '/'], check=True)

if __name__ == '__main__':
    main()
