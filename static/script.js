let labels = [];
let temperatures = [];

const ctx = document.getElementById("chart");

const chart = new Chart(ctx, {
    type: "line",
    data: {
        labels: labels,
        datasets: [{
            label: "Global Temperature",
            data: temperatures,
            borderColor: "red",
            backgroundColor: "rgba(255,0,0,0.2)",
            tension: 0.3,
            fill: true,
            pointRadius: 4
        }]
    },
    options: {
        animation: true,
        scales: {
            y: {
                title: {
                    display: true,
                    text: "Temperature"
                }
            },
            x: {
                title: {
                    display: true,
                    text: "Time"
                }
            }
        }
    }
});


async function updateData(){

    const res = await fetch("/data");
    const data = await res.json();

    let time = new Date().toLocaleTimeString();

    labels.push(time);
    temperatures.push(data.temperature);

    // keep only last 20 points
    if(labels.length > 20){
        labels.shift();
        temperatures.shift();
    }

    chart.update();

    document.getElementById("rate").innerText = data.warming_rate;
    document.getElementById("count").innerText = data.total_points;
}

setInterval(updateData,1000);