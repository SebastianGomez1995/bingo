async function drawBall() {
    const res = await fetch("/draw");
    const data = await res.json();
    
    

    if (!data.current) return;
    await animateBall(data.current)
    const letter = getLetter(data.current);
    document.getElementById("current-ball").innerText = `${letter} - ${data.current}`;
;   

    const ball = document.querySelector(
        `.ball[data-number="${data.current}"]`
    );

    if (ball) ball.classList.add("active");
}

function getLetter(num) {
    if (num <= 15) return "B";
    if (num <= 30) return "I";
    if (num <= 45) return "N";
    if (num <= 60) return "G";
    return "O";
}

function animateBall(finalNumber) {
    return new Promise(resolve=>{
        const display = document.getElementById("current-ball");
    let count = 0;

    const interval = setInterval(() => {
        const random = Math.floor(Math.random() * 75) + 1;
        const letter = getLetter(random);
        display.innerText = `${letter} - ${random}`;
        display.style.transform = "scale(1.2)";
        
        count++;

        if (count > 20) { // duración de la animación
            clearInterval(interval);

            const finalLetter = getLetter(finalNumber);
            display.innerText = `${finalLetter} - ${finalNumber}`;
            display.style.transform = "scale(1)";
            resolve();
        }
    }, 80);


    })
     // velocidad
}


