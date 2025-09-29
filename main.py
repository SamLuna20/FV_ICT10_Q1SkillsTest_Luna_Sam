from pyscript import document, display

def placeOrder(e):
    #getting user's answer on the form
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    number = document.getElementById("number1").value
    email = document.getElementById("email1").value

    #getting all the selected (checked) choices
    checked_boxes = document.querySelectorAll("#orderForm input[type=checkbox]:checked")
    #computing the total order of the user
    total = sum(int(cb.value) for cb in checked_boxes)

    #to show orderSummary by removing d-none class
    document.getElementById("orderSummary").classList.remove("d-none")
    
    #displaying user's answer for the orderSummary
    display(" " + name,target="cname")
    display(" " + address,target="cad")
    display(" " + number,target="cnum")
    display(" " + email,target="em")
    display(" ₱" + str(total), target="total")