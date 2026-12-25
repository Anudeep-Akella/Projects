# Task Tracker Command Line Application
------------------------
A Task tracker command line application which was build to track your tasks from anywhere in the system.Built the application to be executed on a linux system. It stores all the tasks in a hidden file in home directory. It stores the file in .json format inside your home directory.

## Application Functionalities
----
You can use the following functionalities of the application to better track your tasks.
1. Adding a task
2. updating the task 
3. deleting a task
4. Changing the task status
5. Listing all the tasks 

## Running The Application
------
Clone the application from the repository. Give the execution previliges to the application in your system. This is a command line application make sure that you are able to access your command line.

The following are the commands to be utilized for tracking your tasks
1. add *\<Your Task\>*
2. update *task id* *\<Your New Task\>*
3. delete *task id*
4. list *todo | in-progress | done*

Listing not only lists all the tasks. It can even help in filtering the tasks based on their status present.

You can run it in two different ways:

----
Make sure that you have python installed in your system for running it.

Using Python:

`python main.py <your command> <sub command>`

Your commands are mentioned above. Sub commands are the commands like task id, your task etc.

Using commands directly:

Place the applicaiton in the user executable files and call the application directly with `task-cli` command.

For example:

```task-cli add your task```

----
### Attention
This is not an entire application still needs additional funtionality to be added. But a good first application for developing a python scripts that can be executed through the command line.


