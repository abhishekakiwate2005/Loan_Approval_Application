document.getElementById("loanForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    let loader = document.getElementById("loader");
    loader.style.display = "block";

    let formData = new FormData(this);
    let data = {};

    formData.forEach((value, key) => {
        data[key] = value;
    });

    let response = await fetch('/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });

    let result = await response.json();

    loader.style.display = "none";

    let resultText = document.getElementById("result");
    let probText = document.getElementById("probability");

    resultText.innerText = "Result: " + result.result;

    if (result.result === "Approved") {
        resultText.className = "approved";
    } else {
        resultText.className = "rejected";
    }

    probText.innerText = "Approval Probability: " + result.probability + "%";
    document.getElementById("explanation").innerText = result.explanation;
});
