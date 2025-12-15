from sys import stderr, exit
from argparse import ArgumentParser
from spider import Spider


def configure_parser():
    parser = ArgumentParser(prog="Spider", description="Scrapper for image")

    parser.add_argument(
    'URL',
    type=str,
    help='url to get img from'
    )

    parser.add_argument(
    '-p', 
    type=str,
    default='./data/',
    help="Indicate where image are stored. Défaut: ./data/."
    )

    parser.add_argument(
    '-r',
    action='store_true',
    help='Enables the recursive download mode.'
    )

    parser.add_argument(
    '-l',
    type=int,
    default=1,
    help='Indicates the maximum depth level N' \
        '(only relevant if -r is active). Default: 5 if -r is present.'
    )

    return parser

def main():

    parser = configure_parser()
    args = parser.parse_args()
    max_depth = 1
    if args.r:
        if args.l == 1:
            max_depth = 5
        else:
            max_depth = args.l
            if max_depth < 1:
             print("Error: The maximum depth level (-l) must be at least 1.", file=stderr)
             exit(1)
    else:
        if args.l != 1:
         print("Warning: The -l option is ignored because the -r (recursive) option was not specified.", file=stderr)

    try:
        Spider(args, max_depth)
    except Exception as e:
       print(f"Erreur d'exécution: {e}", file=stderr)
       exit(1)
    
    print("\n--- Spider Configuration Summary ---")
    print(f"Target URL: {args.URL}")
    print(f"Save Path (-p): {args.p}")
    print(f"Recursive Mode (-r): {args.r}")
    print(f"Final Max Depth: {max_depth}")


if __name__ == '__main__':
    main()
