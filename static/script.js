const form = document.getElementById('mainForm');
if (form) {
 const journeyInputs = [...form.querySelectorAll('input[name="journey"]')];
 const toggle = () => {
   const journey = form.querySelector('input[name="journey"]:checked')?.value || 'new';
   form.querySelectorAll('.new-only').forEach(el => el.hidden = journey !== 'new');
   form.querySelectorAll('.existing-only').forEach(el => el.hidden = journey !== 'existing');
   form.querySelectorAll('[name="budget_amount"]').forEach(el => { el.disabled = (journey === 'new' && el.closest('.existing-only')) || (journey === 'existing' && el.closest('.new-only')); });
   form.querySelectorAll('.journey-card').forEach(card => card.classList.toggle('selected', card.querySelector('input').checked));
 };
 journeyInputs.forEach(el => el.addEventListener('change', toggle)); toggle();
}
