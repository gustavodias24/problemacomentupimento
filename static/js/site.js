const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(open));
  });
}

const citySearch = document.getElementById('citySearch');
if (citySearch) {
  citySearch.addEventListener('input', () => {
    const term = citySearch.value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    document.querySelectorAll('[data-city]').forEach(card => {
      const value = card.dataset.city.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
      card.style.display = value.includes(term) ? '' : 'none';
    });
  });
}
