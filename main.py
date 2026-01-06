from pyscript import display, document

def calculate_numbers(e):#put e for the event handler #indentation matters
    
    numone = document.getElementById("input1").value
    numtwo = document.getElementById("input2").value

    #I used strip method to check if the input fields are empty or not
    if not numone.strip() or not numtwo.strip():
        display("Please fill in all fields.", target="result", append=False)
        return
    
    num1 = float(numone)
    num2 = float(numtwo)

    if num1 < 0 or num1 > 100 or num2 < 0 or num2 > 100:
        display("Please enter valid scores from 0 to 100.", target="result", append=False)
        return
    
    result = (num1 + num2) / 2 # Calculate the average
    
    # To check if the user passed or failed, I used an if else statement
    if result >= 75:
        display("✅ Passed", target="result", append=False) #displays passed in the result div
   
    #I used else statement to display failed if the result is below 75
    else:
        display("❌ Failed", target="result", append=False)

    display(result, target="output1", append=False) #displays the result in the output div