"""

P1A  GUI to run specific commands and create sequences

Author: Cristian Palencia (intern)

"""

# P1A Command Control GUI
<table align="center">
  <tr>
    <td style="text-align: center; padding-right: 20px;">
      <img src="./img/command.png" width="300px" alt="Command Tab">
      <br>
      Command Tab
    </td>
    <td style="text-align: center; padding-left: 20px;">
      <img src="./img/sequence.png" width="300px" alt="Sequencing Tab">
      <br>
      Sequencing Tab
    </td>
  </tr>
</table>


# About
The purpose of the GUI is to run test on specific commands on the P1A systems (solely P1A for now). Specifically, it allows people with less familiarity with coding (Python) to run necessary commands to run tests. It provides the capability to initialize HBot and configure to sample at the click of a button. Additionally, it provides a drag and drop functionality in order to create sequences and ajust necessary parameters for commands.



# Installation

## Installing PyQt5
PyQt is the primary library that is necessary to run the GUI and all of its features. To make the GUI work this is the only library that needs to be installed!

LINUX:

to install on Linux (if python already downloaded) simply paste this code onto terminal:

	sudo apt install python3-pyqt5

WINDOWS:

On windows we can use pip to install PyQt5:
	
	pip install pyqt5



# Feature Explanation

## Log Window

To the far right of the screen we have a log window that uses the logging module to give live updates on 'Get...' commands or to confirm values.

<p align="center">
  <img src="./img/logger.png" width="50%">
</p>
<p align="center">
  Logger Element
</p>

## First Tab 'Commands'

<p align="center">
  <img src="./img/command.png" width="50%">
</p>
<p align="center">
  Command Tab
</p>

The first tab on the GUI has three main properties:

1. Check L3/L4 Version: At the top of the first tab we have two buttons --> 'Get L3 Version' and 'Get L4 Version'. As the name of these buttons imply, they simply allow the user to check what version is currently implemented.

2. Initialize and Configure: Next we have two important buttons. We can configure to just sample (as of writing this) and we can initialize HBot. Clicking the 'Configure Sample' button will simply go straight ahead and condifure. On the other hand, pressing the "Initialize HBot' button will create a text enter where we can enter one of two values --> 'y' or 'n'. Pressing 'y' will initialize HBot and home. On the other hand, pressing 'n' will initialize HBot but wihtout homing. Furthermore, The GUI has features implemented so that if the user were to enter upper cases rather than lower case that would also work. Additionally, if they were to enter a word with 'y' in it (like 'yes') it would initialize and home. Entering something like 'no' would initialize HBot but would not home.

3. Running singular HBot commands: Lastly, we have a section that initially is disabled. It becomes enabled once the user has clicked 'Configure Sample' and has entered a appropriate value to initialize HBot. Once the next section becomes enabled, we gain access to a drop down menu and 'GO' button. Within the dropdown we have all have all the commands currently available to us (at the moment they are virtually all the HBot commands). Once we have selected a command in the dropdown, we press go to continue with the command. Once we press 'GO' a list of text enters are generated where we can enter all the neccesary parameters for the command to run. Once we type all the parameters. We can press the 'Enter Parameters' button. Once pressed, it will confirm all the entered values in the log window to the right. It will also generate a 'RUN' button. Once certain of the entered values, press 'RUN' to begin the command. 

*Additional note on command runner: there are default values set in parameters.py for all commands. Which will have values already present in all text enters. If all the default values seem appropriate, we can simply run the command with those values. Additionally, if we were to run a command and run values different then the defaults, the GUI would remember (within the same instance of opening the GUI) what those values were. Running them again would result in having the last values show up rather then the defaults.

## Second Tab 'Create Sequence' 

<p align="center">
  <img src="./img/sequence.png" width="50%">
</p>
<p align="center">
  Sequencing Tab
</p>

As the tab title describes, the purpose of the 'Create Sequence' tab is to create your own sequences. The tab uses a drag and drop feature in order to create your own sequence. Once dragged over, commands with parameters will have defaults already present. For example, dragging over an AbsoluteMove to the right portion would look something like this:
	
	~ AbsoluteMove 
	 - x_mm : 0
	 - y_mm : 0

This acts as its own item of the list. We can select this item and do several actions on it.

1. Changing the commands' parameters. In order to change the (0,0) value currently entered for the AbsoluteMove we can simply double click on it (the item). After double clicking, a new tab will open with a very similar format to the singular command runner on the first tab. Once entering the values into the text enters we can press the 'Submit' button at the button. For example, let's say I double clicked on the item and then clicked on the new tab, I would then enter new values like 1 for x_mm and 2 for y_mm. After pressing submit, I can close the tab and see that now the AbsoluteMove now has 1 and 2 rather than two 0s

<p align="center">
  <img src="./img/parameter.png" width="50%">
</p>
<p align="center">
  Parameter Tab
</p>

2. Removing the command: In order to remove a command from a sequence, we can simple press on the item / command and press the 'Backspace' or key on the keyboard.

3. Repeating a command or section of commands: At the bottom of the right portion of the tab we can see a section for 'Repetitions'. In this box we can enter the number of times we want to repeat a command. By default this value will always be 1. To run a singular command, make sure you selected that one command and press 'Shift+R' this will allows us to run that one command as many times as the repetition indicates. If we have two commands we want to run, we simply need to be sure have selected both commands and then press 'Shift+R' once again.

### Running an Entire Sequence
Pressing the large green 'RUN' at the top is not capable of reading portions that are selected, so please do not attempt to use it with that purpose in mind. Instead, the 'RUN' will go one by one and read each command in the list and run the command.

### Save / Open Files
We can save sequences we have created for later use: Saving files is as simple as pressing 'Ctrl+S'. After saving a file we can open that file by pressing 'Ctril+O'

# Adding a New Command or Changing Default Values
To add a command down the line there are two files that need to be changed. testfunctions.py and parameters.py. testfunctions.py is in charge of actually running a command and setting up with sample. To add a new command create a function in here with the necessary parameters in the function definition to make that command work. 

## Step 1: Add a New Command Function
An example of adding a new function "CustomCommand(param1, param2)" would look like the following:

``` python
def CustomCommand(param1, param2):
    command_object = System()

    command_object.param1 = float(param1)
    command_object.param2 = float(param2)

    return command_object

```

#### Important Notes:
- Always convert input strings to the correct types (e.g., float, int, bool).
- The GUI passes all user input as strings, so explicit type conversion is necessary.

Alternatively, if you're creating a getter command, display the output using logger.info():

``` python
def GetCustomCommand():
    command_object = System()

    logger.info(f"Param1: {command_object.param1}")
    logger.info(f"Param2: {command_object.param2}")
```

## Step 2: Define Default Parameters
In parameters.py, update the Parameters dictionary to include the new command and set its default parameter values.

### Example:

``` python
"~ CustomCommand": {
    "param1": 0.0,
    "param2": 5,
    "flag": False
}
```


### Tips
- The command name should begin with a ~ to ensure it's recognized by the sequence builder.
- Each key inside the nested dictionary must match the function parameters exactly.
- These default values will appear automatically in the GUI’s input fields when the command is selected.

This modular setup allows you to scale the GUI easily—just write the function, define the defaults, and it will integrate with both the command runner and the sequence builder tabs.