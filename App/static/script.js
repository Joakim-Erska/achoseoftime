setTimeout(() => {
    document.getElementById("infoText").style.display = "block";
}, 3000);

let userName = "";

function validateName() {
    const name = document.getElementById("nameInput").value;

    fetch("/validate-name", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name })
    })
    .then(res => res.json())
    .then(data => {
        if (!data.valid) {
            document.getElementById("nameError").innerText = data.message;
        } else {
            userName = name;
            document.getElementById("nameSection").style.display = "none";
            document.getElementById("afterNameText").style.display = "block";
            document.getElementById("timeButtons").style.display = "block";
        }
    });
}

function chooseTime(time) {
    fetch("/log-choice", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ choice: time, name: userName })
    });

    alert("Sådär ja, roligare än detta var det inte! Men bra val.: " + time );
}

