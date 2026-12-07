// Hover / focus readouts for the report charts. No dependencies.
(function () {
  // Bar chart: each .col carries data-label and data-value.
  document.querySelectorAll('[data-bars]').forEach(function (chart) {
    var out = document.getElementById(chart.getAttribute('data-bars'));
    var unit = chart.getAttribute('data-unit') || '';
    var cols = chart.querySelectorAll('.col');
    function show(col) {
      cols.forEach(function (c) { c.classList.remove('on'); });
      col.classList.add('on');
      out.innerHTML = '<strong>' + col.dataset.label + '</strong> · ' + col.dataset.value + ' ' + unit;
    }
    cols.forEach(function (col) {
      col.addEventListener('mouseenter', function () { show(col); });
      col.addEventListener('focus', function () { show(col); });
    });
  });

  // Line chart: hit areas carry data-i; the svg carries the point list.
  document.querySelectorAll('[data-line]').forEach(function (svg) {
    var out = document.getElementById(svg.getAttribute('data-line'));
    var pts = JSON.parse(svg.getAttribute('data-points'));
    var unit = svg.getAttribute('data-unit') || '';
    var cross = svg.querySelector('.cross');
    var dot = svg.querySelector('.hover-dot');
    function show(i) {
      var p = pts[i];
      cross.setAttribute('x1', p.x); cross.setAttribute('x2', p.x);
      dot.setAttribute('cx', p.x); dot.setAttribute('cy', p.y);
      out.innerHTML = '<strong>' + p.label + '</strong> · ' + p.value + ' ' + unit;
    }
    svg.querySelectorAll('.hit').forEach(function (r) {
      r.addEventListener('mouseenter', function () { show(+r.dataset.i); });
    });
  });
})();
