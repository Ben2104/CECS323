from menu_definition import menu_main
from db_connection import setup_database
from menu_definition import add_menu, delete_menu, update_menu, list_menu
from part import Part

from function import list_part, list_assembly, list_usage, list_piece_parts, list_vendors


def handle_list_action(action, sess):
    """
    Handle list menu actions by calling the appropriate list function.
    
    :param action: The action string (e.g., "1" for parts, "2" for assembly, etc.)
    :param sess: The database session
    """
    match action:
        case "1":
            list_part(sess)
        case "2":
            list_assembly(sess)
        case "3":
            list_usage(sess)
        case "4":
            list_piece_parts(sess)
        case "5":
            list_vendors(sess)
        case "6":
            return  # Exit back to previous menu


def run_menu_loop(menu, sess):
    """Simple interactive menu runner.

    - If the Menu implementation provides `menu_prompt()` it will be used to
      obtain the action string. Otherwise we fall back to a numeric prompt
      that mirrors the previous behavior.
    - Nested menu actions like `add(sess)`, `delete(sess)`, `update(sess)`,
      and `list_objects(sess)` are handled by recursing into their menus.
    - Actions that are Python expressions (e.g. `func(sess)` or `sess.commit()`)
      are evaluated with `sess` provided in the globals for `eval`.
    """

    while True:
        # Try to get an action via Menu.menu_prompt() when available
        get_prompt = getattr(menu, "menu_prompt", None)
        if callable(get_prompt):
            try:
                action = menu.menu_prompt()
            except Exception as e:
                print("Error showing menu:", e)
                return
        else:
            # Fallback to manual numeric prompt (keeps backward compatibility)
            print("\n" + getattr(menu, "prompt", str(menu)))
            for i, opt in enumerate(getattr(menu, "options", []), start=1):
                prompt = getattr(opt, "get_prompt", None)
                if callable(prompt):
                    text = prompt()
                else:
                    text = getattr(opt, "prompt", str(opt))
                print(f"{i}. {text}")
            choice = input("Select option (number): ").strip()
            if not choice.isdigit():
                print("Please enter a number.")
                continue
            idx = int(choice) - 1
            if idx < 0 or idx >= len(menu.options):
                print("Selection out of range.")
                continue
            opt = menu.options[idx]
            action_getter = getattr(opt, "get_action", None)
            if callable(action_getter):
                action = action_getter()
            else:
                action = getattr(opt, "action", None)

        # Handle nested/menu-routing actions explicitly
        if action == "pass":
            # Convention: 'pass' means return to caller / exit this menu
            return

        if action == "add(sess)":
            run_menu_loop(add_menu, sess)
            continue
        if action == "delete(sess)":
            run_menu_loop(delete_menu, sess)
            continue
        if action == "update(sess)":
            run_menu_loop(update_menu, sess)
            continue
        if action == "list_objects(sess)":
            run_menu_loop(list_menu, sess)
            handle_list_action(action, sess)
            continue

        # Evaluate other actions. Provide `sess` in the evaluation namespace.
        try:
            if isinstance(action, str) and action.startswith("sess."):
                eval(action, globals(), {"sess": sess})
            elif isinstance(action, str):
                result = eval(action, globals(), {"sess": sess})
                if result is not None:
                    print(result)
            else:
                print("Unsupported action type:", type(action))
        except NameError as ne:
            print("Action not implemented or missing function:", ne)
        except Exception as e:
            print("Error executing action:", e)


def main():
    sess = None
    try:
        sess = setup_database()
        run_menu_loop(menu_main, sess)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if sess:
            try:
                sess.close()
            except Exception:
                pass


if __name__ == "__main__":
    main()