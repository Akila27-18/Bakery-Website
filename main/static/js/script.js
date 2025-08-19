document.addEventListener('DOMContentLoaded', function () {
    const heroCarousel = document.querySelector('#heroCarousel');
    if (heroCarousel) {
        new bootstrap.Carousel(heroCarousel, {
            interval: 3000,
            ride: 'carousel'
        });
    }
});
 AOS.init({
    duration: 1000,   // Animation duration (ms)
    offset: 100,      // How far to scroll before animation triggers
    once: true        // Animate only once
  });

