/* ==========================================================================
   Ampy · Service selection in the contact form · direction C (dropdown, multiple choice)
   LOCKED 2026-11-30. Design: julius447/Ampy-main-form → intresseval/c/
   Load ONLY on the homepage (page-id 15417) and /kontakt/ (page-id 17138).

   Turns a regular Bricks checkbox field into a multi-select dropdown. The
   checkboxes are moved into the list but are still Bricks' own, so Bricks
   submits them as usual. The script finds the field itself: the checkbox field
   whose options are Elservice, Laddbox, Elcentral and/or Batterilagring.
   Customer-facing strings stay in Swedish.
   ========================================================================== */
(function () {
  'use strict';
  var SERVICES = ['Elservice', 'Laddbox', 'Elcentral', 'Batterilagring'];
  var X = '<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>';
  var CHEV = '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';

  function isServiceField(group) {
    var boxes = group.querySelectorAll('ul.options-wrapper input[type="checkbox"]');
    if (!boxes.length) return false;
    for (var i = 0; i < boxes.length; i++) if (SERVICES.indexOf(boxes[i].value) === -1) return false;
    return true;
  }

  function enhance(group) {
    if (group.classList.contains('mfi-c')) return;
    var ul = group.querySelector('ul.options-wrapper');
    var boxes = [].slice.call(ul.querySelectorAll('input[type="checkbox"]'));
    var uid = 'mfi-' + Math.random().toString(36).slice(2, 8);
    // Native required on every checkbox would demand ALL boxes ticked; we validate "at least one" ourselves.
    boxes.forEach(function (b) { b.removeAttribute('required'); });

    var lbl = group.querySelector(':scope > label');
    if (lbl) { lbl.id = lbl.id || uid + '-lbl'; lbl.setAttribute('for', uid + '-toggle'); }

    var ctl = document.createElement('div');
    ctl.className = 'mfi-ctl';
    ctl.innerHTML =
      '<div class="mfi-field"><span class="mfi-ph">Välj en eller flera</span><span class="mfi-tags"></span>' +
      '<button type="button" class="mfi-toggle" id="' + uid + '-toggle" aria-expanded="false" aria-controls="' + uid + '-panel"' +
      (lbl ? ' aria-labelledby="' + lbl.id + '"' : ' aria-label="Vad vill du ha hjälp med?"') + '>' + CHEV + '</button></div>' +
      '<div class="mfi-panel" id="' + uid + '-panel" hidden><div class="mfi-row mfi-all">' +
      '<input type="checkbox" id="' + uid + '-all"><label for="' + uid + '-all">Välj alla</label></div></div>' +
      '<p class="mfi-err" role="alert" hidden>Välj minst en tjänst.</p>';
    ul.parentNode.insertBefore(ctl, ul);
    var panel = ctl.querySelector('.mfi-panel');
    panel.appendChild(ul);
    group.classList.add('mfi', 'mfi-c');

    var field = ctl.querySelector('.mfi-field'), tags = ctl.querySelector('.mfi-tags'), ph = ctl.querySelector('.mfi-ph'),
        tog = ctl.querySelector('.mfi-toggle'), all = ctl.querySelector('#' + uid + '-all'), err = ctl.querySelector('.mfi-err');

    function setOpen(o) { group.classList.toggle('is-open', o); tog.setAttribute('aria-expanded', o ? 'true' : 'false'); panel.hidden = !o; }
    function selected() { return boxes.filter(function (b) { return b.checked; }); }
    function nameOf(b) { var l = ul.querySelector('label[for="' + b.id + '"]'); return (l ? l.textContent : b.value).trim(); }

    function render() {
      var on = selected();
      all.checked = on.length === boxes.length;
      boxes.forEach(function (b) { var li = b.closest('li'); if (li) li.classList.toggle('is-on', b.checked); });
      if (on.length) { group.classList.remove('is-invalid'); err.hidden = true; }
      ph.hidden = on.length > 0;
      tags.innerHTML = '';
      on.forEach(function (b) {
        var t = document.createElement('span'); t.className = 'mfi-tag';
        var s = document.createElement('span'); s.textContent = nameOf(b); t.appendChild(s);
        var x = document.createElement('button'); x.type = 'button'; x.innerHTML = X; x.setAttribute('aria-label', 'Ta bort ' + nameOf(b));
        x.addEventListener('click', function (e) { e.stopPropagation(); b.checked = false; b.dispatchEvent(new Event('change', { bubbles: true })); });
        t.appendChild(x); tags.appendChild(t);
      });
      if (!on.length) return;
      // If not all tags fit, show "+N" for the rest.
      var more = document.createElement('span'); more.className = 'mfi-tag mfi-more'; more.hidden = true; tags.appendChild(more);
      var list = [].slice.call(tags.querySelectorAll('.mfi-tag:not(.mfi-more)')), n = 0;
      while (tags.scrollWidth > tags.clientWidth && n < list.length - 1) { list[list.length - 1 - n].hidden = true; n++; more.hidden = false; more.textContent = '+' + n; }
    }

    field.addEventListener('click', function () { setOpen(panel.hidden); });
    ul.addEventListener('click', function (e) { // clicking the empty part of a row toggles too
      var li = e.target.closest('li'); if (!li || e.target.closest('input,label')) return;
      var b = li.querySelector('input[type="checkbox"]'); if (b) { b.checked = !b.checked; b.dispatchEvent(new Event('change', { bubbles: true })); }
    });
    boxes.forEach(function (b) { b.addEventListener('change', render); });
    all.addEventListener('change', function () {
      var target = all.checked; // read first: render() rewrites all.checked during the loop
      boxes.forEach(function (b) { if (b.checked !== target) { b.checked = target; b.dispatchEvent(new Event('change', { bubbles: true })); } });
      render();
    });
    document.addEventListener('click', function (e) { if (!group.contains(e.target)) setOpen(false); });
    group.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { setOpen(false); tog.focus(); } });
    group.addEventListener('focusout', function (e) { if (e.relatedTarget && !group.contains(e.relatedTarget)) setOpen(false); });
    window.addEventListener('resize', render);

    // At least one choice is required. Caught before Bricks' own submit handling (capture phase).
    var form = group.closest('form');
    document.addEventListener('submit', function (e) {
      if (e.target !== form || selected().length) return;
      e.preventDefault(); e.stopImmediatePropagation();
      group.classList.add('is-invalid'); err.hidden = false; setOpen(true);
      try { all.focus({ preventScroll: true }); } catch (_) { all.focus(); }
      group.scrollIntoView({ block: 'center', behavior: 'smooth' });
    }, true);

    render();
  }

  function init() {
    var groups = document.querySelectorAll('[data-mf="formpane"] .brxe-form .form-group');
    for (var i = 0; i < groups.length; i++) if (isServiceField(groups[i])) enhance(groups[i]);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
