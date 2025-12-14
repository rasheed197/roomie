document.querySelectorAll('input[type=text]').forEach(function(textInput) {
    if (textInput.name != 'user_name') {
        textInput.style.display = 'none';
    } 
})


document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('input[type=radio]').forEach(function(radio) {
        radio.addEventListener('change', function() {
            let fieldName = this.name;
            let othersField = document.getElementById(fieldName + '_others');
            let selectedText = this.getAttribute('data-text');  // Get the text from the data-text attribute
            
            if (selectedText === "Other") {
                othersField.style.display = 'block';
            } else {
                othersField.style.display = 'none';
            }

            // Output the selected text to the console or use it as needed
            console.log(fieldName)
            console.log('Selected text:', selectedText);
        });
    });

    // Show the "Others" field if it has an initial value
    document.querySelectorAll('input[type=text]').forEach(function(textField) {
        if (textField.value) {
            textField.style.display = 'block';
        }
    });
});

console.log("Hello Word");