from pyscript import document

def display_info(event=None):
    name = document.getElementById("name").value.strip()
    address = document.getElementById("address").value.strip()
    contact = document.getElementById("contact").value.strip()

    # Get selected food items
    checkboxes = document.querySelectorAll("input[name='food']:checked")
    selected_items = [cb.value for cb in checkboxes]

    if not name or not address or not contact:
        message = "⚠️ Please complete all fields before generating the message."
    elif not selected_items:
        message = "⚠️ Please select at least one item from the menu."
    else:
        items = ", ".join(selected_items)
        message = f"✅ Order for {name}\n📍 Address: {address}\n📞 Contact: {contact}\n🧾 Items Ordered: {items}" # Display the order summary


    document.getElementById("output").innerText = message
