from db_connection import Session
from part import Part
from assembly import Assembly
from usage import Usage
from piecePart import PiecePart
from vendor import Vendor

def list_part(session):
    """
    List all parts, sorted by part number, and print a two-column table
    with headers `part_number` and `part_name`.
    """
    try:
        parts = list(session.query(Part).order_by(Part.part_number))
        if not parts:
            print("No parts found.")
            return

        # Compute column widths from data (use header lengths as minimums)
        hdr_num = "part_number"
        hdr_name = "part_name"
        num_w = max(len(hdr_num), max((len(str(p.part_number)) for p in parts)))
        name_w = max(len(hdr_name), max((len(str(p.part_name)) for p in parts)))

        # Print header and underline
        print(f"{hdr_num:<{num_w}}  {hdr_name:<{name_w}}")
        print(f"{'-' * num_w}  {'-' * name_w}")

        # Print rows
        for part in parts:
            print(f"{str(part.part_number):<{num_w}}  {str(part.part_name):<{name_w}}")
    except Exception as e:
        print("Error listing parts:", e)

def list_assembly(session):
    """
    List all assemblies, sorted by assembly part number, and print a formatted table.
    """
    try:
        assemblies = list(session.query(Assembly).order_by(Assembly.assembly_part_number))
        if not assemblies:
            print("No assemblies found.")
            return

        # Compute column width from data (use header length as minimum)
        hdr = "assembly_part_number"
        col_w = max(len(hdr), max((len(str(a.assembly_part_number)) for a in assemblies)))

        # Print header and underline
        print(f"{hdr:<{col_w}}")
        print(f"{'-' * col_w}")

        # Print rows
        for assembly in assemblies:
            print(f"{str(assembly.assembly_part_number):<{col_w}}")
    except Exception as e:
        print("Error listing assemblies:", e)


def list_usage(session):
    """
    List all usages with usage quantity, parts part number, and assemblies assembly part number.
    """
    try:
        usages = list(session.query(Usage).order_by(
            Usage.parts_part_number, 
            Usage.assemblies_assembly_part_number
        ))
        if not usages:
            print("No usages found.")
            return

        # Compute column widths from data (use header lengths as minimums)
        hdr_qty = "usage_quantity"
        hdr_part = "parts_part_number"
        hdr_asm = "assemblies_assemmbly_part_number"
        
        qty_w = max(len(hdr_qty), max((len(str(u.usage_quantity)) for u in usages)))
        part_w = max(len(hdr_part), max((len(str(u.parts_part_number)) for u in usages)))
        asm_w = max(len(hdr_asm), max((len(str(u.assemblies_assembly_part_number)) for u in usages)))

        # Print header and underline
        print(f"{hdr_qty:<{qty_w}}  {hdr_part:<{part_w}}  {hdr_asm:<{asm_w}}")
        print(f"{'-' * qty_w}  {'-' * part_w}  {'-' * asm_w}")

        # Print rows
        for usage in usages:
            print(f"{str(usage.usage_quantity):<{qty_w}}  {str(usage.parts_part_number):<{part_w}}  {str(usage.assemblies_assembly_part_number):<{asm_w}}")
    except Exception as e:
        print("Error listing usages:", e)


def list_piece_parts(session):
    """
    List all piece parts with part number and vendor ID.
    """
    try:
        piece_parts = list(session.query(PiecePart).order_by(PiecePart.part_number))
        if not piece_parts:
            print("No piece parts found.")
            return

        # Compute column widths from data (use header lengths as minimums)
        hdr_part = "part_number"
        hdr_vendor = "vendor_id"
        
        part_w = max(len(hdr_part), max((len(str(pp.part_number)) for pp in piece_parts)))
        vendor_w = max(len(hdr_vendor), max((len(str(pp.vendor_id)) for pp in piece_parts)))

        # Print header and underline
        print(f"{hdr_part:<{part_w}}  {hdr_vendor:<{vendor_w}}")
        print(f"{'-' * part_w}  {'-' * vendor_w}")

        # Print rows
        for piece_part in piece_parts:
            print(f"{str(piece_part.part_number):<{part_w}}  {str(piece_part.vendor_id):<{vendor_w}}")
    except Exception as e:
        print("Error listing piece parts:", e)


def list_vendors(session):
    """
    List all vendors with vendor ID and supplier name.
    """
    try:
        vendors = list(session.query(Vendor).order_by(Vendor.vendor_id))
        if not vendors:
            print("No vendors found.")
            return

        # Compute column widths from data (use header lengths as minimums)
        hdr_id = "vendor_id"
        hdr_name = "supplier_name"
        
        id_w = max(len(hdr_id), max((len(str(v.vendor_id)) for v in vendors)))
        name_w = max(len(hdr_name), max((len(str(v.supplier_name)) for v in vendors)))

        # Print header and underline
        print(f"{hdr_id:<{id_w}}  {hdr_name:<{name_w}}")
        print(f"{'-' * id_w}  {'-' * name_w}")

        # Print rows
        for vendor in vendors:
            print(f"{str(vendor.vendor_id):<{id_w}}  {str(vendor.supplier_name):<{name_w}}")
    except Exception as e:
        print("Error listing vendors:", e)
    