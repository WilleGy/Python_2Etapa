function mask_telefone(){

    let input = document.getElementById('telefone');
    let numeros = input.value.replace(/\D/g, "");

    let telefone = "";

    if (numeros.length > 0) {
        telefone = '(' + numeros.slice(0, 2);
    }
    if (numeros.length > 2) {
        telefone += ') ' + numeros.slice(2, 7);
    }
    if (numeros.length > 7) {
        telefone = telefone.slice(0, 10) + '-' + numeros.slice(7, 11);
    }

    input.value = telefone;
}
