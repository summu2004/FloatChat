"""Synchronize then process; stop on either failure."""
import argparse
import subprocess
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error('workers must be positive')
    for module, extra in [('ingestion.sync', []), ('processing.pipeline', ['--workers', str(args.workers)])]:
        subprocess.run([sys.executable, '-m', module, *extra], check=True)

if __name__ == '__main__':
    main()
