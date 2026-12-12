#!/usr/bin/env python3

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="General help script for the project.",
        epilog="Example: python3 help.py -t usage",
    )
    parser.add_argument(
        "-t",
        "--topic",
        choices=("usage", "setup", "run", "about"),
        default="usage",
        help="help topic to display",
    )
    return parser


ASCII_ART = (r''' 
   ___
  /   \    ______________________________________
 |  o  |  |  AI SEARCH...                        |
  \___/   |______________________________________|
     \
      \...
''')


TOPICS = {
    "usage": ASCII_ART + """
  Usage :
  python3 help.py                 Show the general usage guide
  python3 help.py --topic setup   Show setup instructions
  python3 help.py --topic run     Show run instructions
  python3 help.py --topic about   Show project information
""",
    "setup": """Setup :
  python3 -m venv .venv
  source .venv/bin/activate
  python3 -m pip install -r requirements.txt
""",
    "run": """Run :
  python3 main.py
""",
    "about": f"""{ASCII_ART}\n About : AI SEARCH is a SEARCH engine powered with AI.""",
}


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    print(TOPICS[args.topic])


if __name__ == "__main__":
    main()
