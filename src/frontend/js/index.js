document.getElementById('btnEntrarSala').addEventListener('click', () => {
    const apelido = document.getElementById('nickname').value.trim();

    if (!apelido) {
        alert('Digite um apelido antes de continuar.');
        return;
    }

    localStorage.setItem('nickname', apelido); 
    console.log(localStorage.getItem('nickname')); // pra eu saber se tá guardando o nome
    window.location.href = 'entrar_sala.html';
});