// serving.love: menu toggle and footer year
{
  const b = document.querySelector('.menu-btn'), n = document.getElementById('nav');
  if (b && n) b.addEventListener('click', () => {
    const o = n.classList.toggle('open');
    b.setAttribute('aria-expanded', o);
  });
  const y = document.querySelector('.yr');
  if (y) y.textContent = new Date().getFullYear();
}
