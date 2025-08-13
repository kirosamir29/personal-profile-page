function sayHello() {
  alert("Hello Iam KIROV!");
}
document.addEventListener('DOMContentLoaded', function() {
  var btn = document.getElementById('hello-btn');
  if (btn) {
    btn.addEventListener('click', sayHello);
  }
});