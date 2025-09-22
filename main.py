from pyscript import display, document

def show(e):
    # to get input values
    yn = document.getElementById("name").value
    age = document.getElementById("age").value
    skewl = document.getElementById("skewl").value
    
    # adding to profile and notes (\n - new line, \t - tab space)
    profile =f"""\n\tProfile\n\t\tName: {yn}\n\t\tAge: {age}\n\t\tSchool: {skewl}\n
    \n\tNotes: 
    \n\t{yn} is {age} years old and studies at {skewl}. 
    \tThis was gathered through input fields 
    \tand displayed using a multiline string in Python via PyScript."""


    # displaying
    document.getElementById("msg").innerText = profile