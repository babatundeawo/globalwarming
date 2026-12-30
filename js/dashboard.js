/* Public Class Dashboard: aggregate counts only, never learner identities. */
(function () {
  "use strict";
  var mount = document.getElementById("dashboard-mount");
  if (!mount) return;

  function escapeHtml(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (char) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char];
    });
  }

  function timeAgo(iso) {
    if (!iso) return "not available";
    var date = new Date(iso);
    if (isNaN(date.getTime())) return "not available";
    var minutes = Math.max(0, Math.floor((Date.now() - date.getTime()) / 60000));
    if (minutes < 1) return "just now";
    if (minutes < 60) return minutes + " minutes ago";
    var hours = Math.floor(minutes / 60);
    if (hours < 24) return hours + " hours ago";
    return Math.floor(hours / 24) + " days ago";
  }

  function stat(value, label) {
    return '<div class="fact"><div class="fv">' + value + '</div><div class="fl">' + label + '</div></div>';
  }

  function render(data) {
    var students = Number(data.total_students) || 0;
    var checkins = Number(data.total_checkins) || 0;
    var average = Number(data.average_progress) || 0;
    var completed = Number(data.completed_students) || 0;
    if (![students, checkins, average, completed].every(Number.isFinite) ||
        students < 0 || checkins < 0 || average < 0 || average > 8 ||
        completed < 0 || completed > students) {
      throw new Error("Invalid aggregate dashboard data");
    }
    mount.innerHTML =
      '<div class="grid grid-4 reveal" style="margin-bottom:10px;">' +
        stat(students, "Learners checked in") +
        stat(checkins, "Total check-ins") +
        stat(average.toFixed(1), "Average lessons completed") +
        stat(completed, "Completed all 8 lessons") +
      '</div>' +
      '<p class="muted" style="font-size:.8rem;margin:0 0 20px;">Summary last updated ' +
        escapeHtml(timeAgo(data.generated_at)) + '.</p>' +
      '<div class="callout callout--note">' +
        '<span class="callout-label">Learner privacy</span>' +
        '<p>This public dashboard displays class totals only. It does not publish learner names, class codes, personal notes, lesson-by-lesson records or links to individual check-ins. Teachers who need to review individual submissions should use the repository Issues area and its access controls.</p>' +
      '</div>';
  }

  function renderEmpty() {
    mount.innerHTML =
      '<div class="callout callout--note"><span class="callout-label">No check-ins recorded yet</span>' +
      '<p>Aggregate class totals will appear after a valid check-in is submitted and the dashboard summary refreshes.</p></div>';
  }

  function renderError() {
    mount.innerHTML =
      '<div class="callout callout--note"><span class="callout-label">Dashboard summary unavailable</span>' +
      '<p>The latest summary could not be loaded. Please try again later; existing learner information is not exposed as a fallback.</p></div>';
  }

  fetch("roster-data.json", { cache: "no-store" })
    .then(function (response) {
      if (!response.ok) throw new Error("Summary not found");
      return response.json();
    })
    .then(function (data) {
      if (!data || typeof data !== "object") throw new Error("Invalid summary");
      if (!(Number(data.total_students) > 0)) renderEmpty();
      else render(data);
    })
    .catch(renderError);
})();
