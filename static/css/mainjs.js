const likeBtn = document.getElementById('likeBtn');
const likeIcon = likeBtn.querySelector('i');

likeBtn.addEventListener('click', function(e) {
  e.preventDefault();

  // Toggle red color
  likeIcon.classList.toggle('text-red-500');

  // Add pop animation
  likeIcon.classList.add('heart-pop');
  setTimeout(() => {
    likeIcon.classList.remove('heart-pop');
  }, 300);
});
