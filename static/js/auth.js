document.addEventListener('DOMContentLoaded', () => {
    const buttons = document.querySelectorAll('.tabs button');
    const forms = document.querySelectorAll('.auth-card form');
    const switchLinks = document.querySelectorAll('form p a');

    function switchToForm(index) {
        buttons.forEach(btn => btn.classList.remove('active'));
        if (buttons[index]) {
            buttons[index].classList.add('active');
        }
        
        forms.forEach(form => form.setAttribute('hidden', true));
        if (forms[index]) {
            forms[index].removeAttribute('hidden');
        }
    }

    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('tab') === 'signup') {
        switchToForm(1);
    } else {
        switchToForm(0);
    }

    buttons.forEach((button, index) => {
        button.addEventListener('click', () => {
            switchToForm(index);
        });
    });

    switchLinks.forEach((link, index) => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetIndex = index === 0 ? 1 : 0;
            switchToForm(targetIndex);
        });
    });
});