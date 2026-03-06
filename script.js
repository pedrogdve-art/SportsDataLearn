document.addEventListener('DOMContentLoaded', () => {

    // 1. Lógica SPA (Navegación TABS)
    const navButtons = document.querySelectorAll('.nav-btn');
    const viewSections = document.querySelectorAll('.view-section');
    const sidebar = document.getElementById('sidebar');

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            // Remueve clase activa de todos
            navButtons.forEach(b => b.classList.remove('active'));
            viewSections.forEach(v => v.classList.remove('active'));

            // Añade clase activa al clicked
            btn.classList.add('active');

            // Muestra el div objetivo
            const targetId = btn.getAttribute('data-target');
            document.getElementById(targetId).classList.add('active');

            // Cierra sidebar en móvil tras click
            if (window.innerWidth <= 768) {
                sidebar.classList.remove('open');
            }

            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    });

    // 2. Lógica Menú Móvil
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');

    if (mobileMenuBtn && sidebar) {
        mobileMenuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });

        // Click fuera del sidebar para cerrar
        document.addEventListener('click', (e) => {
            if (window.innerWidth <= 768 &&
                sidebar.classList.contains('open') &&
                !sidebar.contains(e.target) &&
                !mobileMenuBtn.contains(e.target)) {
                sidebar.classList.remove('open');
            }
        });
    }

    // 3. Botones "Ver Solución"
    const solutionBtns = document.querySelectorAll('.show-solution-btn');

    solutionBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            const nextPanel = e.target.nextElementSibling;

            if (nextPanel && nextPanel.classList.contains('solution-panel')) {
                nextPanel.classList.toggle('hidden');

                if (nextPanel.classList.contains('hidden')) {
                    btn.textContent = "Ver Solución Explicada";
                } else {
                    btn.textContent = "Ocultar Solución";
                }
            }
        });
    });

    // 4. Accordion Logic for Lessons
    const accordionHeaders = document.querySelectorAll('.accordion-header');
    accordionHeaders.forEach(header => {
        header.addEventListener('click', () => {
            const body = header.nextElementSibling;
            const icon = header.querySelector('.toggle-icon');

            // Toggle current
            body.classList.toggle('open');
            if (body.classList.contains('open')) {
                icon.classList.remove('fa-chevron-down');
                icon.classList.add('fa-chevron-up');
            } else {
                icon.classList.remove('fa-chevron-up');
                icon.classList.add('fa-chevron-down');
            }
        });
    });

    // 5. Mark Lesson as Completed Logic
    const markDoneBtns = document.querySelectorAll('.mark-done-btn');
    markDoneBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            const lessonId = btn.getAttribute('data-target');
            const lessonCard = document.getElementById(lessonId);

            if (!lessonCard.classList.contains('completed')) {
                lessonCard.classList.add('completed');
                btn.innerHTML = `<i class="fa-solid fa-check-double"></i> ¡Completado!`;
                btn.classList.remove('btn-outline');
                btn.classList.add('btn-success');

                // Update specific progress bar based on lesson category (py vs sql)
                const category = lessonId.startsWith('py') ? 'py' : 'sql';
                updateProgress(category);
            }
        });
    });

    // Helper: Update lesson progress
    function updateProgress(category) {
        // Find total lessons in category and how many are completed
        const lessons = document.querySelectorAll(`[id^="${category}-"]`);
        const completed = document.querySelectorAll(`[id^="${category}-"].completed`);

        const percentage = (completed.length / lessons.length) * 100;

        const progressBar = document.getElementById(`progress-${category}`);
        const progressText = document.getElementById(`text-${category}`);

        if (progressBar) progressBar.style.width = `${percentage}%`;
        if (progressText) progressText.textContent = `${completed.length}/${lessons.length} Completado`;
    }

});

// Global Function: Code Execution Simulation
// Added to window so inline onclick handlers can access it
window.runCodeSimulation = function (id, expectedOutput, progressIdClass) {
    const btn = event.currentTarget;
    const consoleDiv = document.getElementById(`out-${id}`);

    // Simulate loading
    const originalText = btn.innerHTML;
    btn.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Ejecutando...`;
    btn.disabled = true;

    setTimeout(() => {
        consoleDiv.classList.remove('hidden');
        consoleDiv.innerHTML = `<pre><code>${expectedOutput}</code></pre>`;
        btn.innerHTML = `<i class="fa-solid fa-check"></i> Ejecución Exitosa`;
        btn.classList.remove('btn-primary');
        btn.classList.add('btn-success');

        // Update Exercise Progress if provided
        if (progressIdClass && !btn.hasAttribute('data-completed')) {
            btn.setAttribute('data-completed', 'true');
            updateExerciseProgress(progressIdClass);
        }
    }, 800); // 800ms delay for realism
};

// Helper: Update exercise progress globally 
function updateExerciseProgress(progressId) {
    // We count buttons with 'data-completed' within the same section
    const sectionId = progressId === 'py-exe' ? 'view-exe-python' : 'view-exe-sql';
    const section = document.getElementById(sectionId);
    if (!section) return;

    const completedBtns = section.querySelectorAll('.btn-run[data-completed="true"]');
    const totalExercises = section.querySelectorAll('.challenge-card').length;

    const percentage = (completedBtns.length / totalExercises) * 100;

    const progressBar = document.getElementById(`progress-${progressId}`);
    const progressText = document.getElementById(`text-${progressId}`);

    if (progressBar) progressBar.style.width = `${percentage}%`;
    if (progressText) progressText.textContent = `${completedBtns.length}/${totalExercises} Completados`;
};
