const companyList = document.getElementById("companyList");
const ctx = document.getElementById("chart").getContext("2d");

let chart;

fetch("/companies")
  .then(res => res.json())
  .then(data => {

    data.forEach(c => {
      let div = document.createElement("div");
      div.innerText = c;
      div.className = "company";
      div.onclick = () => loadData(c);
      companyList.appendChild(div);
    });

    loadData(data[0]);
  });

function loadData(symbol) {
    
  fetch(`/data/${symbol}`)
    .then(res => res.json())
    .then(data => {

      console.log("DATA:", data); // 🔥 DEBUG

      if (!data || data.length === 0) return;

      const labels = data.map(d => d.Date);
      const prices = data.map(d => d.Close);
      const ma = data.map(d => d["7 Day MA"]);

      let last = data[data.length - 1];

      // Cards update
      document.getElementById("price").innerText = last.Close.toFixed(2);
      document.getElementById("return").innerText = last["Daily Return"].toFixed(4);
      document.getElementById("ma").innerText = last["7 Day MA"].toFixed(2);

      if (chart) chart.destroy();

      chart = new Chart(ctx, {
        type: "line",
        data: {
          labels: labels,
          datasets: [
            {
              label: "Close Price",
              data: prices,
              borderWidth: 2
            },
            {
              label: "7 Day MA",
              data: ma,
              borderDash: [5,5],
              borderWidth: 2
            }
          ]
        }
      });

    })
    .catch(err => console.error(err));

    // Fetch prediction
fetch(`/predict/${symbol}`)
  .then(res => res.json())
  .then(pred => {

    const future = pred.predictions;

    // Extend labels
    const futureLabels = [...labels];

    for (let i = 1; i <= future.length; i++) {
        futureLabels.push("Future " + i);
    }

    const extendedPrices = [...prices, ...future];

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
      type: "line",
      data: {
        labels: futureLabels,
        datasets: [
          {
            label: "Actual Price",
            data: prices,
            borderWidth: 2
          },
          {
            label: "Predicted Price",
            data: extendedPrices,
            borderDash: [5,5],
            borderWidth: 2
          }
        ]
      }
    });

  });
}