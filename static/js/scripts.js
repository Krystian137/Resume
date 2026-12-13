document.addEventListener("DOMContentLoaded", function () {
    const nav = document.getElementById("mainNav");
    const progress = document.getElementById("scrollProgress");
    const backToTop = document.getElementById("backToTopBtn");

    function onScroll() {
        const scrollTop = window.scrollY || document.documentElement.scrollTop;
        const docHeight = document.documentElement.scrollHeight - window.innerHeight;

        if (nav) {
            nav.classList.toggle("scrolled", scrollTop > 12);
        }
        if (progress) {
            const pct = docHeight > 0 ? Math.min(100, (scrollTop / docHeight) * 100) : 0;
            progress.style.width = `${pct}%`;
        }
        if (backToTop) {
            backToTop.classList.toggle("visible", scrollTop > 360);
        }
    }

    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    if (backToTop) {
        backToTop.addEventListener("click", function () {
            window.scrollTo({ top: 0, behavior: "smooth" });
        });
    }
});
