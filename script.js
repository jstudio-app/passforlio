(() => {
  const language = document.documentElement.lang;
  const labels = {
    'zh-Hant': ['立即下載', '下一段旅程，即將啟程。', '我們想聽聽你的想法。', '下載連結暫時無法使用，請稍後再試。', '回饋表單暫時無法使用，請以 Email 聯絡我們。'],
    en: ['Download now', 'Your next journey awaits.', 'We would love to hear from you.', 'The download link is temporarily unavailable. Please try again later.', 'The feedback form is temporarily unavailable. Please contact us by email.'],
    ja: ['今すぐダウンロード', '次の旅が、待っています。', 'ご意見をお聞かせください。', 'ダウンロードリンクを利用できません。後ほどお試しください。', 'フォームを利用できません。メールでお問い合わせください。'],
    ko: ['지금 다운로드', '다음 여행이 기다리고 있어요.', '여러분의 이야기를 들려주세요.', '다운로드 링크를 일시적으로 사용할 수 없어요. 나중에 다시 시도해주세요.', '피드백 양식을 사용할 수 없어요. 이메일로 문의해주세요.']
  }[language] || ['Download now', 'Your next journey awaits.', 'Contact us', 'Please try again later.', 'Please contact us by email.'];
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
  const dialog = document.querySelector('#notice');
  const config = window.PASSFOLIO_CONFIG || {};
  document.querySelectorAll('[data-destination]').forEach(link => {
    const key = link.dataset.destination;
    const url = config[key];
    if (url && /^https:\/\//.test(url)) {
      link.href = url;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      if (key === 'appStore') {
        const label = link.querySelector('small');
        if (label) label.textContent = labels[0];
      }
    } else if (dialog) {
      link.addEventListener('click', event => {
        event.preventDefault();
        const download = key === 'appStore';
        document.querySelector('#notice-title').textContent = labels[download ? 1 : 2];
        document.querySelector('#notice-text').textContent = labels[download ? 3 : 4];
        dialog.showModal();
      });
    }
  });
  if (dialog) {
    dialog.querySelectorAll('button').forEach(button => button.addEventListener('click', () => dialog.close()));
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const rect = dialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
    });
  }
})();
