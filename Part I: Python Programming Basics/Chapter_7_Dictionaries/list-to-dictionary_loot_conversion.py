def add_to_inventory(inventory, added_items):
    """Add to the inventory dictionary a list of items from added_items.
    The added_items list can contain multiples of the same item.
    The inventory dictionary stores the items as keys and the
    counts as values.
    """
    for item in added_items:
        inventory.setdefault(item, 0)
        inventory[item] += 1

    return inventory

def display_inventory(inventory):
    """Display the contents of the inventory."""
    print("Inventory:")
    item_total = 0
    for k, v in inventory.items():
        print(str(v) + ' ' + k)
        item_total += v
    print("Total number of items: " + str(item_total))

inv = {'gold coin': 42, 'rope': 1}
dragon_loot = ['gold coin', 'dagger', 'gold coin', 'gold coin', 'ruby']
inv = add_to_inventory(inv, dragon_loot)
display_inventory(inv)