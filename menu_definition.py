from menu import Menu
from option import Option
"""
This little file just has the menus declared.  Each variable (e.g. menu_main) has 
its own set of options and actions.  Although, you'll see that the "action" could
be something other than an operation to perform.

Doing the menu declarations here seemed like a cleaner way to define them.  When
this is imported in main.py, these assignment statements are executed and the 
variables are constructed.  To be honest, I'm not sure whether these are global
variables or not in Python.
"""

# The main options for operating on Departments and Courses.
menu_main = Menu('main', 'Please select one of the following options:', [
    Option("Add", "add(sess)"),
    Option("List", "list_objects(sess)"),
    Option("Delete", "delete(sess)"),
    Option("Update", "update(sess)"),
    Option("Exit this application", "pass")
])

add_menu = Menu('add', 'Please indicate what you want to add:', [
    Option("Part", "add_part(sess)"),
    Option("Assembly", "add_assembly(sess)"),
    Option("Usage", "add_usage(sess)"),
    Option("Piece Parts", "add_piece_parts(sess)"),
    Option("Vendors", "add_vendors(sess)"),
    Option("Exit", "pass")
])

delete_menu = Menu('delete', 'Please indicate what you want to delete from:', [
    Option("Part", "delete_part(sess)"),
    Option("Assembly", "delete_assembly(sess)"),
    Option("Usage", "delete_usage(sess)"),
    Option("Piece Parts", "delete_piece_parts(sess)"),
    Option("Vendors", "delete_vendors(sess)"),
    Option("Exit", "pass")
])

update_menu = Menu('update', 'Please indicate what you want to update:', [
    Option("Part", "update_part(sess)"),
    Option("Assembly", "update_assembly(sess)"),
    Option("Usage", "update_usage(sess)"),
    Option("Piece Parts", "update_piece_parts(sess)"),
    Option("Vendors", "update_vendors(sess)"),
    Option("Exit", "pass")
])

list_menu = Menu('list', 'Please indicate what you want to list:', [
    Option("Part", "list_part(sess)"),
    Option("Assembly", "list_assembly(sess)"),
    Option("Usage", "list_usage(sess)"),
    Option("Piece Parts", "list_piece_parts(sess)"),
    Option("Vendors", "list_vendors(sess)"),
    Option("Exit", "pass")
])
