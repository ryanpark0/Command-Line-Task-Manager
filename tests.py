from functions import *

######## LIST OPTION ########
test_tasks = [
    {
        "name": "Collect unicorn glitter",
        "info": "",
        "rank": 3,
        "due": '05/28/2042',
        "done": True
    },
    {
        'name': 'Build a time machine',
        'info': 'Clean the parabolic collector reflectors',
        'rank': 5,
        'due': '06/05/2042',
        'done': False
    },
    {
        "name": "Take a quantum leap",
        "info": "Ignore all safety rules for best results",
        "rank": 5,
        "due": '06/05/2042',
        "done": False
    }
]
opt_dict = {
    'A': 'List all tasks',
    'L': 'List unfinished tasks',
    'D': 'Delete a task',
    'N': 'Add a new task',
    'U': 'Update a task',
    'Q': 'Quit this program'} # TODO 1: a dictionary to hold the program instructions
opt = None


#print_task(test_tasks[0], name_only = True)
#print_task(test_tasks[1])
#print_tasks_list(test_tasks, show_completed = True, name_only = True, show_idx = True)
#print_tasks_list(test_tasks, show_completed = True, name_only = True)
#print_tasks_list(test_tasks, show_completed = False, name_only = True)

assert delete_task([], 1) == 0
assert delete_task([1, 2], 1) == -1
assert delete_task([1, 2], 9) == -1

assert is_valid_date('02/29/2020') == True
assert is_valid_date('12/32/2010') == False
assert is_valid_date('') == True

assert check_valid_field('name', 'a') == 'name'
assert check_valid_field('name', '') == 'name'
assert check_valid_field('name', 'tada') == 'valid'
assert check_valid_field('rank', '') == 'valid'
assert check_valid_field('rank', '3') == 'valid'
assert check_valid_field('rank', '4') == 'rank'
assert check_valid_field('done', '') == 'done'
assert check_valid_field('done', 'y') == 'valid'
assert check_valid_field('due', '') == 'valid'
assert check_valid_field('due', '10/12/2023') == 'valid'
assert check_valid_field('due', '2/29/2023') == 'due'
assert check_valid_field('money', '2000') == 'money'

assert get_new_task({'name': 'Read', 'info': 'Tolkien', 'rank': '2', 'due': '09/21/2013', 'done': 'y'}) == {'name': 'Read', 'info': 'Tolkien', 'rank': '2', 'due': '09/21/2013', 'done': True}
assert get_new_task({'name': 'Read', 'info': 'Tolkien', 'rank': 2, 'due': '09/21/2013', 'done': 'n'}) == {'name': 'Read', 'info': 'Tolkien', 'rank': 2, 'due': '09/21/2013', 'done':False}
assert get_new_task({'name': 'Read', 'info': 'Harry Potter', 'rank': 3, 'due': '09/25/2013', 'done': 'n'}) == {'name': 'Read', 'info': 'Tolkien', 'rank': 2, 'due': '09/21/2013', 'done': False}
assert get_new_task({'name': 'Read', 'info': 'Tolkien', 'rank': 2, 'due': '09/21/2013', 'done': 'y'}) == {'name': 'Read', 'info': 'Tolkien', 'rank': 2, 'due': '09/21/2013', 'done': True}

assert is_valid_year('1', '1', '2012') == True
assert is_valid_year('2', '2', '999') == False
assert is_valid_year('2', '2', '2004') == True

assert is_valid_month('1', '1', '2012') == True
assert is_valid_month('2', '2', '999') == True
assert is_valid_month('13', '2', '2004') == False

assert is_valid_day('1', '1', '2012') == True
assert is_valid_day('1', '33', '2012') == False
assert is_valid_day('11', '11', '2004') == True

assert days_in_feb('2004') == 29
assert days_in_feb('2002') == 28
assert days_in_feb('200') == 29

assert get_task([{'task_name': 'Read Harry Potter'}, {'task_name': 'Finish homework'}], 1) == -1
assert get_task([{'task_name': 'Read Harry Potter'}, {'task_name': 'Finish homework'}], '10') == None
assert get_task([{'task_name': 'Read Harry Potter'}, {'task_name': 'Finish homework'}], '0') == {'task_name': 'Read Harry Potter'}

assert update_task({'task_name': 'Read Harry Potter', 'done': True, 'rank': 1}, 'done', 'n') == {'task_name': 'Read Harry Potter', 'done': False, 'rank': 1}
assert update_task({'task_name': 'Read Harry Potter', 'done': False, 'rank': 1}, 'rank', 'hi') == 'rank'
assert update_task({'task_name': 'Read Harry Potter', 'done': False, 'rank': 1}, 'rank', '3') == {'task_name': 'Read Harry Potter', 'done': False, 'rank': 3} 


