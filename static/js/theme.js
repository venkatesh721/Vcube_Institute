(() => {
    const themeToggle = document.querySelector('.theme-toggle');
    const themeIcon = document.querySelector('.theme-toggle-icon');

    if (!themeToggle || !themeIcon) {
        return;
    }

    const updateToggle = (theme) => {
        const nextTheme = theme === 'dark' ? 'light' : 'dark';
        themeIcon.textContent = nextTheme === 'dark' ? '☾' : '☀';
        themeToggle.setAttribute('aria-label', `Switch to ${nextTheme} mode`);
        themeToggle.setAttribute('title', `Switch to ${nextTheme} mode`);
    };

    const currentTheme = document.documentElement.dataset.theme || 'light';
    updateToggle(currentTheme);

    themeToggle.addEventListener('click', () => {
        const nextTheme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
        document.documentElement.dataset.theme = nextTheme;
        localStorage.setItem('vcube-theme', nextTheme);
        updateToggle(nextTheme);
    });
})();
