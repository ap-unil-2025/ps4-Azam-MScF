"""
Problem 4: Data Persistence with JSON
Learn to use Python modules (imports) and save data to files using JSON.
"""

import json
import os
# Note: json is a built-in Python module for working with JSON data


def save_to_json(data, filename):
    """
    Save data to a JSON file.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except (IOError, json.JSONDecodeError):
        return False



def load_from_json(filename):
    """
    Load data from a JSON file.
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError):
        return None



def save_contacts_to_file(contacts, filename="contacts.json"):
    """
    Save a list of contacts to a JSON file.
    """
    return save_to_json(contacts, filename)


def load_contacts_from_file(filename="contacts.json"):
    """
    Load contacts from a JSON file.
    """
    data = load_from_json(filename)
    return data if isinstance(data, list) else []


def append_contact_to_file(contact, filename="contacts.json"):
    """
    Load existing contacts, add a new contact, and save back to file.
    """
    contacts = load_contacts_from_file(filename)
    contacts.append(contact)
    return save_to_json(contacts, filename)


def backup_file(source_filename, backup_filename):
    """
    Create a backup copy of a file.
    """
    data = load_from_json(source_filename)
    if data is None:
        return False
    return save_to_json(data, backup_filename)


def get_file_stats(filename):
    """
    Get statistics about a JSON file.
    """
    file_stats = {
        'exists': False,
        'type': 'other',
        'count': 0,
        'size_bytes': 0
    }

    if not os.path.exists(filename):
        return file_stats

    file_stats['exists'] = True
    try:
        file_stats['size_bytes'] = os.path.getsize(filename)
    except OSError:
        file_stats['size_bytes'] = 0

    data = load_from_json(filename)
    if isinstance(data, list):
        file_stats['type'] = 'list'
        file_stats['count'] = len(data)
    elif isinstance(data, dict):
        file_stats['type'] = 'dict'
        file_stats['count'] = len(data.keys())
    else:
        file_stats['type'] = 'other'
        file_stats['count'] = 0

    return file_stats


def merge_json_files(file1, file2, output_file):
    """
    Merge two JSON files containing lists.
    """
    data1 = load_from_json(file1)
    data2 = load_from_json(file2)

    # Both must be lists to merge
    if not isinstance(data1, list) or not isinstance(data2, list):
        return False

    merged_list = data1 + data2
    return save_to_json(merged_list, output_file)


def search_json_file(filename, key, value):
    """
    Search a JSON file (containing a list of dicts) for items matching a key-value pair.
    """
    data = load_from_json(filename)
    if not isinstance(data, list):
        return []
    search_results = []
    for item in data:
        if isinstance(item, dict) and item.get(key) == value:
            search_results.append(item)
    return search_results


# Test cases
if __name__ == "__main__":
    print("Testing JSON File Operations...")
    print("-" * 50)

    # Test 1: save_to_json and load_from_json
    print("Test 1: save_to_json and load_from_json")
    test_data = {'name': 'Alice', 'age': 25, 'city': 'Paris'}
    save_to_json(test_data, 'test_data.json')
    loaded_data = load_from_json('test_data.json')
    print(f"Saved and loaded: {loaded_data}")
    assert loaded_data == test_data
    print("✓ Passed\n")

    # Test 2: save_contacts_to_file and load_contacts_from_file
    print("Test 2: save and load contacts")
    test_contacts = [
        {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'},
        {'name': 'Bob', 'phone': '555-0002', 'email': 'bob@email.com'}
    ]
    save_contacts_to_file(test_contacts, 'test_contacts.json')
    loaded_contacts = load_contacts_from_file('test_contacts.json')
    print(f"Loaded {len(loaded_contacts)} contacts")
    assert len(loaded_contacts) == 2
    assert loaded_contacts[0]['name'] == 'Alice'
    print("✓ Passed\n")

    # Test 3: append_contact_to_file
    print("Test 3: append_contact_to_file")
    new_contact = {'name': 'Charlie', 'phone': '555-0003', 'email': 'charlie@email.com'}
    append_contact_to_file(new_contact, 'test_contacts.json')
    updated_contacts = load_contacts_from_file('test_contacts.json')
    print(f"After append: {len(updated_contacts)} contacts")
    assert len(updated_contacts) == 3
    print("✓ Passed\n")

    # Test 4: backup_file
    print("Test 4: backup_file")
    backup_file('test_contacts.json', 'test_contacts_backup.json')
    backup_data = load_from_json('test_contacts_backup.json')
    print(f"Backup created with {len(backup_data)} items")
    assert len(backup_data) == 3
    print("✓ Passed\n")

    # Test 5: get_file_stats
    print("Test 5: get_file_stats")
    stats = get_file_stats('test_contacts.json')
    print(f"File stats: {stats}")
    assert stats is not None
    assert stats['exists'] == True
    assert stats['type'] == 'list'
    assert stats['count'] == 3
    print("✓ Passed\n")

    # Test 6: merge_json_files
    print("Test 6: merge_json_files")
    list1 = [1, 2, 3]
    list2 = [4, 5, 6]
    save_to_json(list1, 'list1.json')
    save_to_json(list2, 'list2.json')
    merge_json_files('list1.json', 'list2.json', 'merged.json')
    merged = load_from_json('merged.json')
    print(f"Merged list: {merged}")
    assert merged == [1, 2, 3, 4, 5, 6]
    print("✓ Passed\n")

    # Test 7: search_json_file
    print("Test 7: search_json_file")
    results = search_json_file('test_contacts.json', 'name', 'Alice')
    print(f"Search results: {results}")
    assert len(results) == 1
    assert results[0]['name'] == 'Alice'
    print("✓ Passed\n")

    # Cleanup
    print("Cleaning up test files...")
    for file in ['test_data.json', 'test_contacts.json', 'test_contacts_backup.json',
                 'list1.json', 'list2.json', 'merged.json']:
        if os.path.exists(file):
            os.remove(file)
    print("✓ Cleaned up\n")

    print("=" * 50)
    print("All tests passed! You've mastered JSON file operations!")
