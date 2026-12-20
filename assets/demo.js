(() => {
  const demo = document.querySelector('.demo');
  const panels = [...demo.querySelectorAll('.panel')];
  const field = demo.querySelector('textarea');
  const preview = demo.querySelector('#preview-text');
  const card = demo.querySelector('#card-text');
  const original = preview.textContent;
  const save = demo.querySelector('[data-action="save"]');
  function show(id, focus = true) {
    panels.forEach(panel => { panel.hidden = panel.id !== id; });
    if (focus) document.getElementById(id).querySelector('h3').focus();
  }
  function reset(focus) {
    field.value = '';
    preview.textContent = original;
    card.textContent = '';
    save.disabled = true;
    show('conversation', focus);
  }
  field.addEventListener('input', () => { save.disabled = !field.value.trim(); });
  demo.addEventListener('click', event => {
    switch (event.target.dataset.action) {
      case 'preview': show('preview'); break;
      case 'edit':
        field.value = preview.textContent;
        save.disabled = !field.value.trim();
        show('editor', false);
        field.focus();
        break;
      case 'save':
        if (!field.value.trim()) return;
        preview.textContent = field.value;
        field.value = '';
        show('preview');
        break;
      case 'confirm':
        card.textContent = preview.textContent;
        show('card');
        break;
      case 'reset': reset(true); break;
    }
  });
  window.addEventListener('pageshow', () => reset(false));
})();
