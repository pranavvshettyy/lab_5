"""
Inventory System Module

This module provides functionality for managing stock items:
adding, removing, loading, saving, and checking low-stock items.
"""

import json
import logging
from datetime import datetime


# Configure logging
logging.basicConfig(
    filename="inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Global variable
# This dictionary will store all item data
STOCK_DATA = {}


def add_item(item="default", qty=0, logs=None):
    """
    Add an item to the inventory with the given quantity.

    Args:
        item (str): Name of the item.
        qty (int): Quantity to add.
        logs (list): Optional log list to append messages.
    """
    # Fix: Corrects the mutable default argument issue
    if logs is None:
        logs = []
        
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid item or quantity type for add_item.")
        return

    STOCK_DATA[item] = STOCK_DATA.get(item, 0) + qty
    
    # Using lazy formatting for logging (best practice)
    logs.append("%s: Added %d of %s" % (str(datetime.now()), qty, item))
    logging.info("Added %d of %s. Current stock: %d", qty, item, STOCK_DATA[item])


def remove_item(item, qty):
    """
    Remove a quantity of an item from inventory.

    Args:
        item (str): Name of the item.
        qty (int): Quantity to remove.
    """
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid item or quantity type for remove_item.")
        return

    if item not in STOCK_DATA:
        logging.warning("Tried to remove %d of non-existent item '%s'.", qty, item)
        return

    STOCK_DATA[item] -= qty
    if STOCK_DATA[item] <= 0:
        del STOCK_DATA[item]
        logging.info("Removed all of %s from inventory.", item)
    else:
        logging.info("Removed %d of %s. Remaining stock: %d", qty, item, STOCK_DATA[item])


def get_qty(item):
    """
    Get the current quantity of an item.

    Args:
        item (str): Name of the item.

    Returns:
        int: Quantity of the item (0 if not found).
    """
    if item not in STOCK_DATA:
        logging.warning("Item '%s' not found.", item)
        return 0
    return STOCK_DATA[item]


def load_data(file="inventory.json"):
    """
    Load inventory data from a JSON file.

    Args:
        file (str): File path to load data from.
    """
    try:
        # Fix: Added explicit encoding for file handling
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Fix: Safely modifies global variable
        STOCK_DATA.clear()
        STOCK_DATA.update(data)
        logging.info("Data loaded from %s.", file)
        
    except FileNotFoundError:
        logging.warning("%s not found. Starting with empty inventory.", file)
        STOCK_DATA.clear()
    except json.JSONDecodeError:
        logging.error("Error decoding JSON from %s. Using empty inventory.", file)
        STOCK_DATA.clear()


def save_data(file="inventory.json"):
    """
    Save inventory data to a JSON file.

    Args:
        file (str): File path to save data to.
    """
    try:
        # Fix: Added explicit encoding for file handling
        with open(file, "w", encoding="utf-8") as f:
            json.dump(STOCK_DATA, f, indent=4)
        logging.info("Data saved to %s.", file)
        
    except OSError as e:
        # Fix: Using specific exception (OSError) instead of a bare or broad except
        logging.error("Error saving data to %s: %s", file, e)


def print_data():
    """
    Print a simple report of current inventory items.
    """
    print("\n--- Items Report ---")
    if not STOCK_DATA:
        print("No items in stock.")
        return
    for item, qty in STOCK_DATA.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """
    Check for items with stock below the given threshold.

    Args:
        threshold (int): Minimum stock level.

    Returns:
        list: Items below the threshold.
    """
    result = [item for item, qty in STOCK_DATA.items() if qty < threshold]
    logging.info("Low stock items (below %d): %s", threshold, result)
    return result


def main():
    """
    Example main function demonstrating inventory operations.
    """
    logs = []

    add_item("apple", 10, logs)
    add_item("banana", 2, logs)
    add_item("orange", 1, logs)

    remove_item("apple", 3)
    remove_item("orange", 1)

    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())

    save_data()
    load_data()
    print_data()

    print("\n--- Action Logs ---")
    for log_entry in logs:
        print(log_entry)


if __name__ == "__main__":
    main()