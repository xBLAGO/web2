/* Offline illustration only. No API, storage, analytics or actual Help operation. */
(() => {
  'use strict';
  const root = document.querySelector('[data-demo]');
  if (!root) return;
  const ru = document.documentElement.lang === 'ru';
  const initial = root.dataset.defaultText;
  const labels = ru ? {
    conversation: ['Сначала — своими словами.', 'Личный разговор помогает разобраться в просьбе. Не каждую его подробность нужно показывать другим.'],
    preview: ['Вы решаете, что показать.', 'Это полный текст будущей карточки. Аудитория примера — только соседи; реального списка людей здесь нет.'],
    editing: ['Слова можно изменить.', 'После правки вы снова увидите весь текст и аудиторию. До подтверждения карточка остаётся черновиком.'],
    confirmed: ['Так появляется возможность помочь.', 'Сосед видит только тот текст, который вы одобрили. Личный разговор не становится частью карточки.'],
    reset: 'Пример сброшен. Начните разговор заново.',
    review: 'Это предпросмотр. Текст ещё не подтверждён.',
    final: 'Показан вымышленный вид карточки после вашего подтверждения. Ничего не отправлено.'
  } : {
    conversation: ['First, in your own words.', 'A private conversation helps clarify the request. Not every detail belongs in a card for other people.'],
    preview: ['You decide what to show.', 'This is the complete card text. The fictional audience is neighbours only; there is no real recipient list here.'],
    editing: ['You can change the words.', 'After editing, you will review the complete text and audience again. The card stays a draft until confirmation.'],
    confirmed: ['An opportunity to help.', 'A neighbour sees exactly the text you approved. Your private conversation is not part of the card.'],
    reset: 'The example has been reset. Start the conversation again.',
    review: 'This is a preview. The text has not been confirmed.',
    final: 'A fictional view of the card after your confirmation. Nothing was sent.'
  };
  let stage = 'conversation';
  let draft = initial;
  let confirmed = null;
  const input = root.querySelector('textarea');
  const previewText = root.querySelector('[data-preview-text]');
  const finalText = root.querySelector('[data-final-text]');
  const announcement = root.querySelector('[data-announcement]');
  const save = root.querySelector('[data-action="save"]');
  const confirm = root.querySelector('[data-action="confirm"]');

  function validate() {
    const empty = !input.value.trim();
    save.disabled = empty;
    input.setAttribute('aria-invalid', String(empty));
    root.querySelector('#empty-warning').hidden = !empty;
  }
  function show(next, focus = true) {
    stage = next;
    root.querySelectorAll('[data-panel]').forEach(panel => { panel.hidden = panel.dataset.panel !== next; });
    root.querySelector('[data-aside-title]').textContent = labels[next][0];
    root.querySelector('[data-aside-description]').textContent = labels[next][1];
    const step = next === 'conversation' ? 0 : next === 'confirmed' ? 2 : 1;
    root.querySelectorAll('[data-step]').forEach(el => {
      if (Number(el.dataset.step) === step) el.setAttribute('aria-current', 'step');
      else el.removeAttribute('aria-current');
    });
    if (focus) {
      const target = root.querySelector('[data-panel="' + next + '"] [data-focus]') || root.querySelector('[data-action="preview"]');
      target.focus({ preventScroll: true });
      target.scrollIntoView({ block: 'nearest' });
    }
  }
  function reset(focus = true) {
    draft = initial;
    confirmed = null;
    input.value = '';
    input.defaultValue = '';
    input.removeAttribute('aria-invalid');
    previewText.textContent = '';
    finalText.textContent = '';
    root.querySelector('#empty-warning').hidden = true;
    save.disabled = true;
    confirm.disabled = false;
    announcement.textContent = focus ? labels.reset : '';
    show('conversation', focus);
  }
  root.addEventListener('click', event => {
    const button = event.target.closest('button[data-action]');
    if (!button || !root.contains(button)) return;
    const action = button.dataset.action;
    if (action === 'reset') { reset(); return; }
    if (action === 'preview' && stage === 'conversation') {
      previewText.textContent = draft;
      announcement.textContent = labels.review;
      show('preview');
    } else if (action === 'edit' && stage === 'preview') {
      confirmed = null;
      finalText.textContent = '';
      input.value = draft;
      validate();
      announcement.textContent = '';
      show('editing');
    } else if (action === 'save' && stage === 'editing' && input.value.trim()) {
      draft = input.value.trim();
      previewText.textContent = draft;
      confirmed = null;
      announcement.textContent = labels.review;
      show('preview');
    } else if (action === 'cancel' && stage === 'editing') {
      input.value = draft;
      announcement.textContent = labels.review;
      show('preview');
    } else if (action === 'confirm' && stage === 'preview' && draft.trim()) {
      confirmed = draft;
      finalText.textContent = confirmed; // exact last preview, never HTML.
      announcement.textContent = labels.final;
      show('confirmed');
    }
  });
  input.addEventListener('input', validate);
  window.addEventListener('pageshow', event => { if (event.persisted) reset(false); });
  reset(false);
})();
