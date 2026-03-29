document.addEventListener("DOMContentLoaded", function () { 
    // 🔥 Hero Section Fade-Out Effect (Fixed)
    window.addEventListener("scroll", function () {
        let hero = document.querySelector(".hero1");
        if (hero) {
            hero.style.opacity = window.scrollY > 100 ? "0.5" : "1";
            hero.style.transition = "opacity 0.5s ease-in-out";
        }
    });

    // ✅ Fix: Click Event Listener for Manage Cars Button
    let manageCarsBtn = document.querySelector(".manage-cars-btn");
    if (manageCarsBtn) {
        manageCarsBtn.addEventListener("click", function () {
            window.location.href = this.getAttribute("data-url");
        });
    }
});

document.addEventListener("DOMContentLoaded", function() {
    const faqItems = document.querySelectorAll(".faq-item");

    faqItems.forEach((item) => {
        const question = item.querySelector(".faq-question");
        const answer = item.querySelector('.faq-answer');
        question.addEventListener("click", () => {
            const isOpen = item.classList.contains('open');

            // Close all
            faqItems.forEach((other) => {
                if (other !== item) {
                    other.classList.remove('open');
                    const a = other.querySelector('.faq-answer');
                    if (a) a.style.maxHeight = null;
                }
            });

            // Toggle current
            if (isOpen) {
                item.classList.remove('open');
                if (answer) answer.style.maxHeight = null;
            } else {
                item.classList.add('open');
                if (answer) answer.style.maxHeight = answer.scrollHeight + 'px';
            }
        });
    });
});
