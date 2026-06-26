def print_options(keys_options):
    """
    Given a dictionary, print the keys
    and values as the formatted options:
     {key} - {value}
    """
    for key, val in keys_options.items():
        final = f' {key} - {val}'
        print(final)
        
######## LIST OPTION ########
def print_task(task, name_only = False):
    """
    param: task (dict) - a dictionary object that is
            assumed to have the following string keys:
    - "name": a string with the task's name
    - "info": a string with the task's details/description
            (the field is not displayed if the value is empty)
    - "rank": an integer, representing the task's priority
    - "due": a valid date-string in the US date format: 
            <MM>/<DD>/<YEAR>
    - "done": a Boolean representing whether a task is completed or not

    param: name_only (Boolean) - by default, set to False.
            If True, then only the name of the task is printed.
            Otherwise, displays the formatted task fields as requested.

    returns: None; only prints the task values
    """
    fields = ("info", "rank", "due", "done")
    print(f"{task['name']}") # the name of the task is always displayed
    if name_only == False: # if we didn’t want to display only the name
          for field in fields:
                  print(f" * {field} - {task[field]}")# TODO output the rest of the fields

def print_tasks_list(task_list, name_only = False,
                     show_completed = False, show_idx = False):
    """
    param: task_list (list) - a list containing dictionaries with
            the task data
    param: name_only (Boolean) - by default, set to False.
            If True, then only the name of the task is printed.
            Otherwise, displays the formatted task fields.
            Passed as an argument into the helper function.
    param: show_completed (Boolean) - by default, set to False.
            If False, then only the unfinished tasks are shown.
            If True, all tasks (completed as well as unfinished) 
            are displayed.
    param: show_idx (Boolean) - by default, set to False.
            If False, then the index of the task is not displayed.
            Otherwise, displays the "{idx} - " before the
            task name.

    returns: None; only prints the task values from the task_list

    Helper functions:
    - print_task() to print individual tasks
    """
    print("-"*50)
    num_shown = 0
    for idx, task in enumerate(task_list): # process each task in the list
        if task["done"] == True and show_completed == False: 
            continue # skip completed tasks
        if show_idx: # if the index of the task needs tobe displayed
            print(f"{idx} - ", end="") # Hint: idx need not be the same as num_shown and use enumerate at for loop above
        print_task(task, name_only)
        num_shown += 1
    print(f"Showing {num_shown} results")
    print("-"*50)

######## DELETE OPTION ########

def delete_helper(task_collection):
    """
    param: task_collection (list) - holds all tasks;
            maps an integer ID/index to each task object (a dictionary)

    The function warns the user and returns, if there's nothing to delete.
    The function displays all tasks to the user and interactively allows
    the user to select the task ID, which needs to be deleted.
    If an invalid option or a task ID was given, displays a warning and
    returns without modifying the collection.

    Helper functions:
    - print_tasks_list
    - print_task
    - delete_task

    returns: None; directly modifies task_collection to remove tasks.
    """
    if not task_collection:
        print("WARNING: there is nothing to delete.")
        return

    print("Which task would you like to delete?")
    print_tasks_list(task_collection, True, True, True) # # TODO: make sure to set each keyword parameter = True
    print("::: Enter the number corresponding to the task ID")
    print("::: or enter A to delete all tasks in the collection.")
    choice = input("> ")
    if choice == "A": ### only accept upper-case
        task_collection.clear() # Delete all tasks
        print("Success! Deleted all tasks!")
        return
    elif not choice.isdigit(): ### if the user didn't enter a number
        print(f"WARNING: '{choice}' is an invalid option!")
        return

    result = delete_task(task_collection, choice)
    if type(result) == dict:
        print("Success! Deleted the task:")
        print_task(result)
    else: ### prints an error as the item with that ID is not found
        print(f"WARNING: '{choice}' is not found!")

def delete_task(task_collection, int_id):
    """
    param: task_collection (list) - holds all tasks;
           an integer ID indexes each task (stored as a dictionary)
    param: int_id (str) - a string that is supposed to represent
           an integer ID that indexes the task in the list

    returns:
    0 - if the collection is empty.
    -1 - if the provided parameter is not a string or if it is not a string
    that contains a valid integer >=0 representing the task’s position on the list.
    Otherwise, returns the item (dict) that was removed from the
    provided collection.
    """
    if not task_collection:
        return 0
    if type(int_id) != str or not int_id.isdigit():
        return -1

    id_num = int(int_id)
    if id_num < 0 or id_num >= len(task_collection):
        return -1

    return task_collection.pop(id_num)

def is_valid_year(date_list): 
    """
    The function ...
    """
    dates = date_list
    if type(dates[2]) == int:
        return False
    else:
        if int(dates[2]) < 1000:
            return False
    return True

def is_valid_month(date_list):
    """
    The function ...
    """
    dates = date_list
    if 1 <= int(dates[0]) <= 12:
        return True
    else:
        return False
    
def is_valid_day(date_list):
    """
    The function ...
    """
    num_days = {
        1: 31,
        2: 28,
        3: 31,
        4: 30,
        5: 31,
        6: 30,
        7: 31,
        8: 31,
        9: 30,
        10: 31,
        11: 30,
        12: 31
    }

    dates = date_list
    
    if dates[0].isdigit() and 1 <= int(dates[0]) <= 12:
        num_days[2] = days_in_feb(dates[2])
        if dates[1].isdigit() and 1 <= int(dates[1]) <= num_days[int(dates[0])]:
            return True
        else:
            return False
        
def days_in_feb(year):
    '''
    param: year (str): stores an empty string or a valid year
    
    '''
    
    if (int(year) % 4 == 0 and int(year) % 100 != 0) or (int(year) % 400) == 0:
        return 29
    else:
        return 28

def is_valid_date(date_str):
    """
    param: date_str (str) - stores either an empty string
            or a date in the `MM/DD/YYYY` format

    If the string is not empty and has the 3 required
    date components, the function checks each date component
    using the helper functions.

    Helper functions:
    - is_valid_year - only checks the year (a str, only digits,
        contains 1000 or above)
    - is_valid_month - only checks the month (accepts both
        formats: when the month has a leading 0, e.g. "02"
        as well when it does not, e.g., just "2")
    - is_valid_day - checks that the month is valid before
        checking that day is also correct (calls days_in_feb()); 
        accepts both formats: when the day has a leading 0, 
        e.g. "07", as well when it does not, e.g., just "7"
    - days_in_feb - is called in is_valid_day() if the
        provided month is Feb to check if the given day
        is correct

    returns: True, if date_str is empty;
    returns False if the date_str does not have the 3 required
        date components (formed by splitting on the slash character);
    otherwise, returns a Boolean value based on the result
    of the helper functions.
    """
    if len(date_str) != 0 and len(date_str.split('/')) == 3:
        dates = date_str.split('/')
        if is_valid_year(dates) and is_valid_month(dates) and is_valid_day(dates):                         
            return True
        else:
            return False
    elif len(date_str) == 0:
        return True
    else:
        return False

def check_valid_field(field, value):
    """
    param: field (str) - the name of a task field to validate
    param: value (str) - the proposed value for the field

    The function checks that the field is one of the
    expected keys. Expected fields stored in the function are
    ("name", "info", "rank", "due", "done").

    If the field is valid, the function checks that the provided
    value is the correct STRING value for the provided field:
    * `"name"`: a 2 or more characters string with the task’s name.
    * `"info"`: can be an empty string; no further validation is needed.
    * `"due"`: a string storing the date in the `MM/DD/YYYY` format.
        The string can be empty if the task has no due date.
        Checked using is_valid_date()
    * `"rank"`: a string which can be empty or contain one of five
        Fibonacci numbers ('1', '2', '3', '5', '8').
    * `"done"`: a string that contains “y” or “n”

    Helper functions:
    - is_valid_date

    returns:
    the name of the field if the field name is not found or
    if the value for a given field is invalid;
    otherwise, returns "valid"

    """
    fields = ["name", "info", "rank", "due", "done"]# TODO: check that the field name is valid
    fib_nums = ['1', '2', '3', '5', '8']
    if field not in fields:
        return field

    if field == "name":
        if len(value) >= 2:
            return 'valid'
        else:
            return field
    elif field == 'info':
        return 'valid'
    elif field == "due":
        if is_valid_date(value):
            return 'valid'
        else:
            return field
    elif field == "rank":
        if value in fib_nums or value == '':
            return 'valid'
        else:
            return field
    elif field == 'done':
        if value.lower() in ['y', 'n']:
            return 'valid'
        else:
            return field

    return field
    ...

    # TODO: check that the correct empty fields are detected as valid
    if (field == "rank" or field == "due") and value == "":
        return 'valid'

######## ADD OPTION ########

def add_helper(tasks_list):
    """
    param: tasks_list (list) - holds all tasks;
            each task is a dictionary.

    Collects the necessary information from the user and
    attempts to create a new task entry. If the provided
    information was valid, adds the new task to the list.
    Prints the added task via the print_task().
    Otherwise, prints a warning:
    "WARNING: trying to set '{...}' to an invalid option '{...}'!"
    where the first ellipses map to a name of a field and
    the second one is the value that the user provided.

    Helper functions:
    - get_new_task
    - print_task
    - is_valid_date

    The function does not return anything.
    """
    user_dict = {} # TODO: a temporary dictionary to hold user values

    task_fields = {
        "name": "* Enter at least 2 letters for the task name:",
        "info": f"* Enter additional information for this task:",
        "rank": f"* Enter the priority of this task (1, 2, 3, 5, 8):",
        "due": f"* Enter a valid date in the US date format (MM/DD/YEAR):",
        "done": f"* Is this task completed? y/n"
    }
    print("::: Enter the task information:")
    for key in task_fields:
        print(task_fields[key]) # display the prompt
        value = input("> ") # get the data
        user_dict[key] = value # store it in the temporary dictionary
    # print("Validating") ### DEBUGGING
    # for key in ...:
    #     print(f"{key}: '{...[key]}'")

 # Uncomment and run after you implement the get_new_task()
    result = get_new_task(user_dict) # Attempt to create a new task object
    if type(result) == dict:
        print("Success! Adding a new task:")
        tasks_list.append(result) # add the dictionary that was returned
        print_task(result) # print the task that was just added
    else:
        print(f"WARNING: trying to set '{result}' to an invalid option '{user_dict[result]}'!")


def get_new_task(values_dict):
    """
    param: values_dict (dict) - a dictionary that holds
            STRING values for all keys

    Helper functions:
    - check_valid_field 

    For each key and value in the provided dictionary, calls
    the check_valid_field() to verify that they are valid.
    Does not modify values_dict.

    returns: a NEW dictionary that stores the values from the values_dict
        converted to the correct type / value, after each necessary value
        was verified by the check_valid_field().
        The only field that needs conversion is "done", since it is
        supposed to be stored as a Boolean and "rank", stored as an
        int (if its possible to convert it from string).
    Otherwise, returns the name of the invalid key or the valid key that
    stores the invalid data.
    """
    invalid = None
    
    for key, val in values_dict.items():
        if check_valid_field(key, val) != "valid":
            invalid = key
            return invalid
    
        new_dict = values_dict.copy() # Make a copy of the values
    # TODO: Convert the string to Boolean, based on if 'y' or 'n' is stored
        if 'done' in new_dict:
            if new_dict['done'].lower() == 'y':
                new_dict['done'] = True 
            else:
                new_dict['done'] = False
            if new_dict['rank'] != '':
                new_dict['rank'] = int(new_dict['rank'])
    
    # TODO: Convert the string to int for 'rank' field if possible
    # HINT: You can use .isdigit() to check if the string can be converted to an integer
        
    return new_dict

def get_task(task_collection, user_idx):
    """
    param: task_collection (list) - holds all tasks;
            maps an integer ID/index to each task object (a dictionary)
    param: user_idx (str) - a string that is supposed to represent
            an integer ID that corresponds to a valid index in the
            collection

    returns:
    0 - if the collection is empty.
    -1 - if the provided parameter is not a string or if it is not
    a valid integer

    Otherwise, convert the provided string to an integer;
    returns None if the ID is not a valid index in the list
    or returns the existing item (dict) that was requested.
    """
    if task_collection == []:
        return 0
    elif type(user_idx) != str or not user_idx.isdigit():
        return -1
    else:
        user_idx = int(user_idx)
        if user_idx < 0 or user_idx >= len(task_collection):
            return None
        else:
            return task_collection[user_idx]

def update_task(task_dict, key, value):
    """
    Updates the task_dict with the provided key and value.

    param: task_dict (dict) - a valid task dictionary
    param: key (str) - a valid key in the dictionary
    param: value - a valid value, depending on the key

    Helper function:
    - check_valid_field - verifies the validity of the key
    and the value

    Note: Convert the value to Boolean if the key is 'done', based on if 'y' or 'n' is the value.
    Note: Remember that the field 'rank' is supposed to be stored as an integer (if possible)

    returns: the key if either the key or value is invalid;
    otherwise, returns an updated dictionary.
    """
    if not check_valid_field(key, value) == 'valid':
        return key
    else:
        task_dict[key] = value

        if key == 'done':
            if value.lower() == 'y':
                value = True
                task_dict[key] = value
            else:
                value = False
                task_dict[key] = value
        elif key == 'rank':
            if value.isdigit():
                task_dict[key] = int(value)
            else:
                return key
        return task_dict

def update_helper(task_collection):
    """
    param: task_collection (list) - holds all tasks;
            maps an integer ID/index to each task object (a dictionary)

    Helper functions:
    - print_tasks_list
    - print_task
    - print_options
    - get_task
    - update_task

    The function does not return anything.    
    """
    if not task_collection:
        print("WARNING: there is nothing to update.")
        return

    print("Which task would you like to update?")
    print_tasks_list(task_collection, True, True, True) # TODO: make sure to set each keyword parameter = True
    print("::: Enter the number corresponding to the task ID:")
    user_number = input("> ") # get the user input

    user_task = get_task(task_collection, user_number)
    if type(user_task) == dict:
        print("Success! Found:")
        print_task(user_task, True) # display only the name of the task
    elif user_task == 0:
        print("WARNING: there is nothing to update.")
        return
    elif user_task == -1:
        print(f"WARNING: '{user_number}' is an invalid option!")
        return
    else:
        print(f"WARNING: '{user_task}' is not found!")
        return

    print("Which field would you like to update?")
    print_options(user_task) # display the selected task object: its keys and values
    print("::: Enter the field name:")
    user_key = input("> ") # get the key as an input
    if user_key not in user_task:
        print(f"WARNING: '{user_key}' is an invalid field!")
        return

    print(f"::: Enter the {user_key} information instead of '{user_task[user_key]}':")
    user_data = input("> ") # get the data

    updated_task = update_task(user_task, user_key , user_data) # send the specific task to update
    if type(updated_task) == dict:
        print("Success!")
        print_task(updated_task, False)
        #print(task_collection) ### DEBUGGING
    else:
        print(f"WARNING: trying to set '{user_key}' to an invalid value '{user_data}'!") # error when trying to set the given key to an invalid value provided by the user

        
            
        

        
    

    


    
    
