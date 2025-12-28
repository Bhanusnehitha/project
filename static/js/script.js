async function predictPM25() {

    const data = {
        temperature: document.getElementById("temp").value,
        humidity: document.getElementById("humidity").value,
        wind_speed: document.getElementById("wind").value,
        pressure: document.getElementById("pressure").value,
        cloud_cover: document.getElementById("cloud").value,
        latitude: document.getElementById("lat").value,
        longitude: document.getElementById("lon").value
    };

    const response = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();
    const pm25 = result.predicted_pm25;

    let category = "";
    let color = "";

    if (pm25 <= 50) {
        category = "Good";
        color = "green";
    } else if (pm25 <= 100) {
        category = "Moderate";
        color = "orange";
    } else if (pm25 <= 300) {
        category = "Poor";
        color = "red";
    } else {
        category = "Severe";
        color = "darkred";
    }

    document.getElementById("result").innerHTML =
        `Predicted PM2.5 Level: <strong>${pm25}</strong><br>
         Air Quality: <strong style="color:${color}">${category}</strong>`;
}
