const API_URL = (window.__APP_CONFIG__ && window.__APP_CONFIG__.API_URL)
    ? window.__APP_CONFIG__.API_URL
    : "http://127.0.0.1:5000/predict";

async function checkSpam() {

    const subject = document.getElementById("subject").value.trim();
    const message = document.getElementById("message").value.trim();

    if (subject === "" || message === "") {
        alert("Please enter both subject and email message.");
        return;
    }

    document.getElementById("loading").style.display = "block";
    document.getElementById("result").style.display = "none";

    try {

        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                subject: subject,
                message: message
            })
        });

        const data = await response.json();

        document.getElementById("loading").style.display = "none";
        document.getElementById("result").style.display = "block";

        const prediction = document.getElementById("prediction");
        const confidence = document.getElementById("confidence");
        const bar = document.getElementById("bar");

        if (data.prediction === "Spam") {
            prediction.innerHTML = "🚫 SPAM EMAIL";
            prediction.style.color = "red";
            bar.style.background = "#ff3b30";
        } else {
            prediction.innerHTML = "✅ SAFE EMAIL";
            prediction.style.color = "green";
            bar.style.background = "#00c853";
        }

        confidence.innerHTML =
            "Confidence : " + data.confidence.toFixed(2) + "%";

        bar.style.width = data.confidence + "%";

    } catch (error) {

        document.getElementById("loading").style.display = "none";

        alert("Cannot connect to Flask server.\nMake sure backend is running.");

        console.error(error);

    }

}