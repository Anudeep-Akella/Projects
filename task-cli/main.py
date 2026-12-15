# A task tracker CLI application

"""
To do: 

Add, Update, and Delete tasks

Mark a task as in progress or done

List all tasks

List all tasks that are done

List all tasks that are not done

List all tasks that are in progress

Task Prooperties:

id: A unique identifier for the task

description: A short description of the task

status: The status of the task (todo, in-progress, done)

createdAt: The date and time when the task was created

updatedAt: The date and time when the task was last updated

"""
import os
import json as js
import argparse 
from datetime import datetime as dt

FILE = 'tasks.json'
STATUSES = ('to-do','in-progress','done')

# ======================================================================================
    # Functionalities
# ======================================================================================
def load_file():
    if not os.path.exists(FILE):
        return []
    with open(FILE,'r') as file:
        try:
            return js.load(file)
        except js.JSONDecodeError:
            return []

def is_present(description):
    for task in tasks:
        if task[description]:
            return True
        
def cmd_add(args):

    if is_present(args.description):
        return "Already Present"
    
    if len(tasks) == 0:
        new_id = 1
    else:
        new_id = max(tasks['id'] for task in tasks)

    new_task = {
        'id': new_id,
        'description':args.description,
        'status': "to-do",
        'createAt': dt.now().isoformat()
    }
    tasks.append(new_task)

    with open(FILE,'w') as f:
        js.dump(tasks,f,indent=4)

    return f"New task was created with ID:{new_id}"
    

def cmd_update():
    pass

def cmd_delete():
    pass

def cmd_list():
    pass

def cmd_mark_in_progress():
    pass

def cmd_mark_done():
    pass


# ======================================================================================
    # Commands
# ======================================================================================

def build_parser():
    parser = argparse.ArgumentParser(prog='task-cli',description="A command line application for task tracking.")
    sub = parser.add_subparsers(dest="command",required=True)

    p = sub.add_parser("add",help="Add a new task")
    p.add_argument("description",help="task description")
    p.set_defaults(func=cmd_add)

    p = sub.add_parser("update",help="update a task")
    p.add_argument("id",type=int,help="task id to update")
    p.add_argument("description",help="New description")
    p.set_defaults(func=cmd_update)

    p = sub.add_parser("delete",help="delete a task")
    p.add_argument("id",type=int,help="task id to delete")
    p.set_defaults(func=cmd_delete)

    p = sub.add_parser("list",help="list all the tasks or filter by status")
    p.add_argument("status",choices = STATUSES,help="filter by status")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("mark-in-progress",help="mark a task status as in-progress")
    p.add_argument("id",type=int,help="task-id")
    p.set_defaults(func=cmd_mark_in_progress)

    p=sub.add_parser("mark-done",help="mark a task status as done")
    p.add_argument("id",type=int,help="task-id")
    p.set_defaults(func=cmd_mark_done)

    return parser

args = build_parser().parse_args()
tasks = load_file()
args.func(args)