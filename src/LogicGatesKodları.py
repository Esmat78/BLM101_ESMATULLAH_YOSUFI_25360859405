
print("***WELCOME TO LOGICAL GATE IN PYTHON***")
response = ""
# it is for result
carry = ""
# it is for carry in full adder and half adder
counter = 1
# it is for just giving one time input in full adder can be checked in line 84
def AND_Gate(input1,input2):
    """the AND is 1 when the two bits are 1 and 0 in others
    """
    if(input1 =="1" and input2=="1"):
        # this condition is for being the two numbers 1
        return "1"
    else:
        # if the two numbers be diffrent the and operation is 0
        return "0"
def Or_Gate(input1,input2): 
    """the OR gate is 1 when one of the input is 1 and 0 when the two inputs are 0"""

    if(input1 == "1" or input2 =="1"):
        # this condition is for being the one of numbers 1
        return "1"
        
    else:
        # if the two numbers be diffrent the and operation is 0
        return "0"
def NOT_Gate(input1):
    """the NOT gate is reverse option of input when the input is 1 it is 0 and when the input is 0 the Not is 1"""
    if (input1 =="1"):
        return "0"
    elif(input1 =="0"):
        return "1"
def XOR_Gate(input1,input2):
    """the XOR gate is 1 when just one of inputs be 1 and 0 at others"""
       
    if(input1==input2):
        # this condition is for being similar in xor
        return "0"
        
    else:
        # if the two numbers be diffrent the XOR is 1
        return "1"
def Half_Adder_Gate(input1,input2):
    """the half adder gate is with two inputs and two outputs\nevery two bits have a carry but this carry doesn't affect the two next bits\nthe carry out is the and of two inputs and the sum is xor of two inputs"""
    return AND_Gate(input1,input2),XOR_Gate(input1,input2)
    # the AND gate is for carry 
    # the XOR gate is for sum of every two bits
def Full_Adder_Gate(input1,input2,carry_in):
        """the full adder gate is with three inputs and two outputs while the carry of previous two bits
affect the next two bits with adding with it.
the carry out is just one binary number (0 or 1) which is found by or of result of and of two inputs 
with result of xor of tow inputs with carry like this.
and the sum is xor of two inputs with carry in (a XOR b XOR c)."""
        input_Xor = XOR_Gate(input1,input2)
        response  = XOR_Gate(input_Xor,carry_in)
        # the above two function is for measuring of sum that is the XOR of two inputs with with carry in 
        
        carry = Or_Gate(AND_Gate(input_Xor,carry_in),AND_Gate(input1,input2))
        # it is for for measuring the carry that adds with next bits and is founded by OR gate result of two AND functions
       
        return carry,response       
    
        


try:     
     
    Operation = int(input("please enter the GATE will be used:\n1)AND\t2)OR \n3)NOT\t4)XOR\n5)Half_adder\t6)Full_adder\nEnter your choice: "))
    dict_of_logic_gates = {1:"AND GATE",2:"OR GATE",3:"NOT GATE",4:"XOR GATE",5:"HALF ADDER GATE",6:"FULL ADDER GATE"}
    # it is just for showing like menu for being easier
    if (Operation != 3): 
        # two inputs is wanted when the user doesn't choose the not gate
        number1 = input("enter the 4_bited binary: ")
        number2 = input("enter the 4_bited binary: ")
    else: 
        # when the choice of user is NOT gate
        number1 = input("enter the 4_bited binary: ")
        number2 = "0000"
    if (len(number1)== 4 and len(number2)== 4)and(number1.isdigit() and number2.isdigit()):
            # this condition is for being fore digits

            for i in range(len(number1)):
                if ((number1[i] == "1" or number1[i] =="0")and(number2[i]=="1" or number2[i] == "0")):
                    # this is for being the entered input as 0 and 1 because the inputs are String
                    index_input1 = number1[len(number1)-i-1]
                    index_input2 = number2[len(number2)-i-1]
                    # these two assignment is for taking the number from right to left
                    if (Operation == 1):    
                        response = AND_Gate(index_input1,index_input2) + response
                    elif(Operation == 2):
                        response =  Or_Gate(index_input1,index_input2) + response
                    elif(Operation == 3):
                        response =NOT_Gate(index_input1) + response
                    elif(Operation == 4):
                        response = XOR_Gate(index_input1,index_input2) + response
                    elif(Operation == 5):
                            carry= Half_Adder_Gate(index_input1,index_input2)[0]+carry
                            response = Half_Adder_Gate(index_input1,index_input2)[1]+response         
                    elif(Operation == 6):
                        while (counter == 1):
                            carry_in = input("Enter the carry in(0 or 1): ")
                            counter +=1
                        if(carry_in == "1" or carry_in =="0"):
                            carry = Full_Adder_Gate(index_input1,index_input2,carry_in)[0]+carry
                            response = Full_Adder_Gate(index_input1,index_input2,carry_in)[1]+response
                            carry_in = Full_Adder_Gate(index_input1,index_input2,carry_in)[0]
                            # the carry in is for changing the carry in with carry out of previous bits
                        else:
                            print("Enter a valid carry in(0 or 1)") 
                            break
                        
                            
                    else:
                        response = "invallid(without 1 and 0)"
            if(Operation == 5):
                print(f"The carry is: "+carry)
                
            elif(Operation == 6):
                
                print("The carry is: "+ carry[0])
                
            print(f"THE {dict_of_logic_gates[Operation]} OF {number1} AND {number2} IS: "+response)
            # it is for printing the result or response to console

    else:
            print("'please Enter 4 BIT BINARY NUMBER'") 
            # it will be showed when the user enters a string of digits but less or more of 4 digits
except:
     print("Value Error Enter the integer(1-6)!!")
        #it will be showed when the user enters an invalid type for Operation like string,list...   





        
                
