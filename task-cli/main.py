#!/usr/bin/env python3

"""
Task Tracker Command line Application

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
# Importing Libraries
import os
import json as js
import argparse 
from datetime import datetime as dt
import sys
from pathlib import Path


FILE = Path.home() / '.tasks.json'  # Tasks storage Path
STATUSES = ('to-do','in-progress','done') # all the tasks statuses

#=====================================================================================
# STORAGE FUNCTIONALITIES
#=====================================================================================

def load_file():
    """Loads the file content to read otherwise helps in creating a file."""
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE,'r',encoding='utf-8') as file:
            content = file.read().strip()
            return js.loads(content) if content else []
    except js.JSONDecodeError:
        print(f"Error: {FILE} was corrupted or not valid JSON.")
        sys.exit(1)

def find_task(tasks,task_id):
    """Find a particular task based on the given task id. If it is not present it is gonna give the value as None."""
    return next((t for t in tasks if t['id'] == task_id),None)

def next_id(tasks):
    """To give a new unique id to every new task. Here it just adds a new value to the largest id present in the tasks. """
    return max((t['id'] for t in tasks),default=0) + 1

def require_task(task,task_id):
    """Helps in retrieving the required task for any further functionality. If task is not present it exits"""
    task = find_task(task,task_id)
    if task is None:
        print("No such task")
        sys.exit(1)
    return task

def save_tasks(tasks):
    """This function writes the entire data back into the external file."""
    with open(FILE,'w',encoding='utf8') as f:
        js.dump(tasks,f,indent=4)


# ======================================================================================
    # COMMAND FUNCTIONS
# ======================================================================================
      
def cmd_add(args):
    """Command function for adding a new task to the list of tasks."""
    tasks = load_file()
    new_id = next_id(tasks)
    tasks.append({
        'id': new_id,
        'task':args.description,
        'status': "to-do",
        'createdAt': dt.now().isoformat(),
        'updatedAt':dt.now().isoformat()
    })
    save_tasks(tasks)
    print(f"New task was created with ID:{new_id}")
    

def cmd_update(args):
    """Command function for updating a task that is already present in the list of tasks."""
    tasks = load_file()
    task = require_task(tasks,args.id)
    task["task"] = args.description
    task['updatedAt'] = dt.now().isoformat()
    save_tasks(tasks)
    print(f"Task with ID:{args.id} was updated.")

def cmd_delete(args):
    """Command function for deleting a particular task present in the tasks file."""
    tasks = load_file()
    tasks = [t for t in tasks if t['id'] != args.id ]
    save_tasks(tasks)
    print(f"Task with ID:{args.id} was deleted.")
    
def _mark(args,status):
    """Command function for marking a new status to a given task."""
    tasks = load_file()
    task = require_task(tasks,args.id)    
    task['status'] = status
    task['updatedAt'] = dt.now().isoformat()
    save_tasks(tasks)
    print(f"Task with ID: {args.id} was marked as {status}")


def cmd_mark_in_progress(args):
    """Command function for marking a task status as in-progress."""
    _mark(args,"in-progress")

def cmd_mark_done(args):
    """Command function for marking a task status as done."""
    _mark(args,'done')

def cmd_list(args):
    """Command for listing all the tasks present in a structured way based on a status."""
    tasks = load_file()
    if args.status:
        tasks = [t for t in tasks if t['status'] == args.status]

    if not tasks:
        print("No tasks found.")
        return

    tasks = sorted(tasks, key=lambda t: t["id"])
    id_w = max(len("ID"), max(len(str(t["id"])) for t in tasks))
    status_w = max(len("STATUS"), max(len(t["status"]) for t in tasks))
    task_w = max(len("TASK"), max(len(t["task"]) for t in tasks))

    header = f"{'ID':<{id_w}}  {'STATUS':<{status_w}}  {'TASK':<{task_w}}  {'CREATED':<19}  UPDATED"
    print(header)
    print("-" * len(header))
    for t in tasks:
        print(
            f"{t['id']:<{id_w}}  {t['status']:<{status_w}}  {t['task']:<{task_w}}  "
            f"{t['createdAt']:<19}  {t['updatedAt']}"
        )



# ======================================================================================
    # COMMANDS
# ======================================================================================

def build_parser():
    """Command line builder for building the use of command functions."""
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
    p.add_argument("status",nargs="?",default=None,choices = STATUSES,help="filter by status")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("mark-in-progress",help="mark a task status as in-progress")
    p.add_argument("id",type=int,help="task-id")
    p.set_defaults(func=cmd_mark_in_progress)

    p=sub.add_parser("mark-done",help="mark a task status as done")
    p.add_argument("id",type=int,help="task-id")
    p.set_defaults(func=cmd_mark_done)

    return parser

def main():

    args = build_parser().parse_args()
    try:
        args.func(args)
    except KeyboardInterrupt:
        sys.exit(130)

if __name__ == "__main__":
    main()