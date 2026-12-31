/* Browser-only STEM Lab progress and comparative climate charts. */
(function(){
  "use strict";
  var tasks = Array.prototype.slice.call(document.querySelectorAll("[data-lab-task]"));
  if (tasks.length) {
    var key = "gw-stem-lab-v1";
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(key) || "{}") || {}; } catch (e) { saved = {}; }
    function refresh(){
      var done = tasks.filter(function(el){ return !!el.checked; }).length;
      var count = document.getElementById("lab-progress-count");
      var bar = document.getElementById("lab-progress-bar");
      if (count) count.textContent = done + " of " + tasks.length + " investigations complete";
      if (bar) bar.style.width = (done / tasks.length * 100) + "%";
    }
    tasks.forEach(function(el){
      el.checked = !!saved[el.getAttribute("data-lab-task")];
      el.addEventListener("change", function(){
        saved[el.getAttribute("data-lab-task")] = el.checked;
        try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {}
        refresh();
      });
    });
    refresh();
  }

  if (typeof Chart === "undefined") return;
  Chart.defaults.font.family = "'Inter', sans-serif";
  Chart.defaults.color = "#52645F";
  Chart.defaults.plugins.legend.labels.usePointStyle = true;

  var emissions = document.getElementById("chart-country-co2");
  if (emissions) new Chart(emissions, {
    type: "bar",
    data: {
      labels: ["Nigeria", "India", "World", "China", "United States"],
      datasets: [{
        label: "Tonnes CO₂ per person · 2025",
        data: [0.60, 2.19, 4.74, 8.77, 14.50],
        backgroundColor: ["#178391", "#4B9B91", "#8BAFA5", "#E8772E", "#B94A12"],
        borderRadius: 7,
        maxBarThickness: 62
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false }, tooltip: { callbacks: { label: function(c){ return c.raw.toFixed(2) + " tonnes per person"; } } } },
      scales: {
        y: { beginAtZero: true, title: { display: true, text: "Tonnes CO₂ per person" }, grid: { color: "rgba(100,120,110,.15)" } },
        x: { grid: { display: false } }
      }
    }
  });

  var renewables = document.getElementById("chart-country-renewables");
  if (renewables) new Chart(renewables, {
    type: "bar",
    data: {
      labels: ["Brazil", "China", "World", "United States", "India"],
      datasets: [{
        label: "Renewable share of electricity · 2025",
        data: [86.6, 37.0, 33.8, 25.6, 24.1],
        backgroundColor: ["#178391", "#4B9B91", "#8BAFA5", "#E8772E", "#B94A12"],
        borderRadius: 7,
        maxBarThickness: 62
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false }, tooltip: { callbacks: { label: function(c){ return c.raw.toFixed(1) + "% of electricity"; } } } },
      scales: {
        y: { beginAtZero: true, max: 100, title: { display: true, text: "Share of electricity (%)" }, grid: { color: "rgba(100,120,110,.15)" } },
        x: { grid: { display: false } }
      }
    }
  });
})();