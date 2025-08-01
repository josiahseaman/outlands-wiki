import sys

from parse_people import parse_html_file
from parse_groups import parse_html_file as parse_groups_html
from merge_data import merge_people_groups
from merge_arms import merge_data
from phase1_processor import create_person_files
from check_personid import clean_arms_data


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [args...]")
        print("Available commands:")
        print("  parse-people <input_file>")
        print("  parse-groups <input_file>")
        print("  merge-people-groups")
        print("  merge-arms")
        print("  create-personas")
        print("  check-personid")
        sys.exit(1)
    
    command = sys.argv[1]
    args = sys.argv[2:]
    
    if command == "parse-people":
        if len(args) != 1:
            print("Usage: python main.py parse-people <input_file>")
            sys.exit(1)
        parse_html_file(args[0])
    
    elif command == "parse-groups":
        if len(args) != 1:
            print("Usage: python main.py parse-groups <input_file>")
            sys.exit(1)
        parse_groups_html(args[0])
    
    elif command == "merge-people-groups":
        merge_people_groups()
    
    elif command == "merge-arms":
        merge_data()
    
    elif command == "create-personas":
        create_person_files()
    
    elif command == "check-personid":
        clean_arms_data()
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == '__main__':
    main()
