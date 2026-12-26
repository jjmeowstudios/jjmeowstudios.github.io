(() => {
  const menu = document.querySelector('.xp-menu');
  menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => { menu.open = false; }));
  menu.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      menu.open = false;
      menu.querySelector('summary').focus();
    }
  });
  document.addEventListener('click', event => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });
  const data = JSON.parse(document.getElementById('xp-data').textContent);
  const tabs = [...document.querySelectorAll('[role="tab"]')];
  const panel = document.getElementById('xp-panel');
  function selectTab(tab) {
    const key = tab.dataset.key;
    const item = data[key];
    tabs.forEach(button => {
      button.setAttribute('aria-selected', String(button === tab));
      button.tabIndex = button === tab ? 0 : -1;
    });
    panel.setAttribute('aria-labelledby', tab.id);
    document.getElementById('xp-panel-title').textContent = item.title;
    document.getElementById('xp-panel-desc').textContent = item.desc;
    const points = document.getElementById('xp-panel-points');
    points.replaceChildren(...item.points.map(point => {
      const li = document.createElement('li');
      li.textContent = point;
      return li;
    }));
    const image = document.getElementById('xp-panel-img');
    image.src = '/site-assets/xtrivo-' + key + '.webp';
    image.alt = tab.textContent.trim();
  }
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => selectTab(tab));
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      else if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      else return;
      event.preventDefault();
      selectTab(tabs[next]);
      tabs[next].focus();
    });
  });
})();
