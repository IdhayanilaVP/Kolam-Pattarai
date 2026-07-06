// ---------------------- Main Dropdown ----------------------
function handleMainDropdown() {
    const mainValue = document.getElementById('mainDropdown').value;
    const dynamicDiv = document.getElementById('dynamicContent');
    dynamicDiv.innerHTML = '';

    if(mainValue === 'divine') {
        dynamicDiv.innerHTML = `
            <select id="divineDropdown" onchange="handleDivineDropdown()">
                <option value="">-- Select --</option>
                <option value="krishna">Krishna</option>
                <option value="hanuman">Hanuman</option>
                <option value="vinayagar">Vinayagar</option>
            </select>
        `;
    } 
    else if(mainValue === 'kalaichithiram') {
        dynamicDiv.innerHTML = `
            <select id="kalaDropdown" onchange="handleKalaDropdown()">
                <option value="">-- Select --</option>
                <option value="1">Spiral</option>
                <option value="2">Square Circle</option>
                <option value="3">Flower</option>
                <option value="4">Star</option>
                <option value="5">Hexagon</option>
                <option value="6">Circle</option>
            </select>
            <div id="kalaInput"></div>
        `;
    }
    else if(mainValue === 'muggu') {
        dynamicDiv.innerHTML = `
            <select id="mugguDropdown" onchange="handleMugguDropdown()">
                <option value="">-- Select --</option>
                <option value="pulliplay">Pulliplay</option>
                <option value="kolamplayground">Kolam Playground</option>
            </select>
            <div id="mugguInput"></div>
        `;
    }
    else if(mainValue === 'interweave') {
        dynamicDiv.innerHTML = `
            <select id="interDropdown" onchange="handleInterDropdown()">
                <option value="">-- Select --</option>
                <option value="random">Generate Random Design</option>
                <option value="number">Generate from Design Number</option>
            </select>
            <div id="interInput"></div>
        `;
    }
    else if(mainValue === 'mandela') {
        dynamicDiv.innerHTML = `<button id="generateBtn">Generate</button>`;
        document.getElementById('generateBtn').addEventListener('click', () => runPythonModule('mandela'));
    }
    else if(mainValue === 'cartoon') {
        dynamicDiv.innerHTML = `
            <select id="cartoonDropdown" onchange="handleCartoonDropdown()">
                <option value="">-- Select --</option>
                <option value="doremon">Doremon</option>
                <option value="shinchan">Shinchan</option>
                <option value="pikachu">Pikachu</option>
                <option value="naruto">Naruto</option>
                <option value="spongebob">Spongebob</option>
                <option value="batman">Batman</option>
            </select>
            <div id="cartoonInput"></div>
        `;
    }
    else if(mainValue === 'kolamlab') {
        dynamicDiv.innerHTML = `<button onclick="openKolamLab()">Open Kolam Lab</button>`;
    }
    else if(mainValue === 'exit') {
        dynamicDiv.innerHTML = `<h3>🌹Where Kolam is drawn, Blessings find their Way!🌹 Thank You!❤️</h3>`;
    }
}

// ---------------------- Divine Kolam ------------------------
function handleDivineDropdown() {
    const val = document.getElementById('divineDropdown').value;
    const dynamicDiv = document.getElementById('dynamicContent');

    if(val) {
        const existingBtn = document.getElementById('divineGenerateBtn');
        if(existingBtn) existingBtn.remove();

        const btn = document.createElement("button");
        btn.id = "divineGenerateBtn";
        btn.innerText = "Generate";
        btn.onclick = () => runPythonModule(val);
        dynamicDiv.appendChild(btn);
    }
}

// ---------------------- Kalaichithiram ----------------------
function handleKalaDropdown() {
    const val = document.getElementById('kalaDropdown').value;
    const inputDiv = document.getElementById('kalaInput');
    inputDiv.innerHTML = '';

    if(val === '1') {
        inputDiv.innerHTML = `
            <input type="number" id="outerLoop" placeholder="Number of Outer Loops(Eg:16)">
            <input type="number" id="innerLoop" placeholder="Number of Inner Loops(Eg:18)">
            <input type="number" id="startSize" placeholder="Starting Circle Size(Eg:150)">
            <button onclick="submitKala('1')">Submit</button>
        `;
    } else if(val === '2') {
        inputDiv.innerHTML = `
            <input type="number" id="sideLength" placeholder="Side Length(Eg:88)">
            <input type="number" id="rotationAngle" placeholder="Rotation Angle(Eg:15)">
            <input type="number" id="forwardStep" placeholder="Forward Step(Eg:50)">
            <input type="number" id="layers" placeholder="Number of Layers(Eg:12)">
            <button onclick="submitKala('2')">Submit</button>
        `;
    } else if(['3','4','5','6'].includes(val)) {
        inputDiv.innerHTML = `<button onclick="submitKala('${val}')">Generate</button>`;
    }
}

function submitKala(type) {
    let data = { design: type };

    if(type === '1') {
        data.outerLoop = document.getElementById('outerLoop').value;
        data.innerLoop = document.getElementById('innerLoop').value;
        data.startSize = document.getElementById('startSize').value;
    } else if(type === '2') {
        data.sideLength = document.getElementById('sideLength').value;
        data.rotationAngle = document.getElementById('rotationAngle').value;
        data.forwardStep = document.getElementById('forwardStep').value;
        data.layers = document.getElementById('layers').value;
    }

    runPythonModule('kalaichithiram', data);
}

// ---------------------- Muggu Canvas -----------------------
function handleMugguDropdown() {
    const val = document.getElementById('mugguDropdown').value;
    const inputDiv = document.getElementById('mugguInput');
    inputDiv.innerHTML = '';

    if(val === 'pulliplay') {
        inputDiv.innerHTML = `
            <select id="pulliDropdown" onchange="handlePulliDropdown()">
                <option value="">-- Select --</option>
                <option value="square">Square</option>
                <option value="diamond">Diamond</option>
                <option value="rectangle">Rectangle</option>
            </select>
            <div id="pulliInput"></div>
        `;
    } else if(val === 'kolamplayground') {
        inputDiv.innerHTML = `<button onclick="openKolamPlayground()">Open Kolam Playground</button>`;
    }
}

function handlePulliDropdown() {
    const val = document.getElementById('pulliDropdown').value;
    const inputDiv = document.getElementById('pulliInput');
    inputDiv.innerHTML = '';

    if(val === 'square') {
        inputDiv.innerHTML = `<input type="number" id="dots" placeholder="Number of Dots(Min:3)">
                              <button onclick="submitPulli('square')">Generate</button>`;
    } else if(val === 'diamond') {
        inputDiv.innerHTML = `<input type="number" id="middleRow" placeholder="Middle Row Number(Min:3)">
                              <button onclick="submitPulli('diamond')">Generate</button>`;
    } else if(val === 'rectangle') {
        inputDiv.innerHTML = `<input type="number" id="rows" placeholder="Number of Rows(Min:3)">
                              <input type="number" id="cols" placeholder="Number of Columns(Min:3)">
                              <button onclick="submitPulli('rectangle')">Generate</button>`;
    }
}

function submitPulli(type) {
    let data = { module: type };

    if(type === 'square') data.dots = document.getElementById('dots').value || 5;
    else if(type === 'diamond') data.middleRow = document.getElementById('middleRow').value || 5;
    else if(type === 'rectangle') {
        data.rows = document.getElementById('rows').value || 5;
        data.cols = document.getElementById('cols').value || 5;
    }

    runPythonModule(type, data);
}

function openKolamPlayground() {
    runPythonModule('kolamplayground');
}

// ---------------------- Interweave Kolam --------------------
function handleInterDropdown() {
    const val = document.getElementById('interDropdown').value;
    const inputDiv = document.getElementById('interInput');
    inputDiv.innerHTML = '';

    if(val === 'random') {
        inputDiv.innerHTML = `
            <select id="randomDropdown">
                <option value="">-- Select --</option>
                <option value="simpleline">Simple Line Weave</option>
                <option value="diamondloop">Diamond Loop</option>
                <option value="spiralnexus">Spiral Nexus</option>
            </select>
            <button onclick="submitInter('random')">Generate</button>
        `;
    } else if(val === 'number') {
        inputDiv.innerHTML = `
            <select id="numberDropdown" onchange="showDesignNumberInput()">
                <option value="">-- Select --</option>
                <option value="simpleline">Simple Line Weave</option>
                <option value="diamondloop">Diamond Loop</option>
                <option value="spiralnexus">Spiral Nexus</option>
            </select>
            <div id="designNumberInput"></div>
        `;
    }
}

function showDesignNumberInput() {
    const val = document.getElementById('numberDropdown').value;
    const inputDiv = document.getElementById('designNumberInput');
    inputDiv.innerHTML = '';

    if(val) {
        inputDiv.innerHTML = `
            <input type="number" id="designNumber" placeholder="Enter Design Number">
            <button onclick="submitInter('number')">Generate</button>
        `;
    }
}

function submitInter(type) {
    let data = {};

    if(type === 'random') {
        const val = document.getElementById('randomDropdown').value;
        if(!val) { alert("Please select a design style"); return; }
        data = { design_type: "random", kolam_style: val };
    } else if(type === 'number') {
        const val = document.getElementById('numberDropdown').value;
        const num = document.getElementById('designNumber').value;
        if(!val || !num) { alert("Please select a design style and enter a number"); return; }
        data = { design_type: "number", kolam_style: val, kolam_number: num };
    }

    runPythonModule('interweave', data);
}

// ---------------------- Cartoon ----------------------------
function handleCartoonDropdown() {
    const val = document.getElementById('cartoonDropdown').value;
    const inputDiv = document.getElementById('cartoonInput');
    inputDiv.innerHTML = '';

    if(val) {
        const btn = document.createElement("button");
        btn.innerText = "Generate";
        btn.onclick = () => runPythonModule(val); // Calls cartoon endpoint
        inputDiv.appendChild(btn);
    }
}

// ---------------------- Kolam Lab ---------------------------
function openKolamLab() {
    const url = "https://pythonandturtle.com/turtle/"; 
    window.open(url, "_blank");
}

// ---------------------- Run Python Module -------------------
function runPythonModule(moduleName, data={}) {
    let url = "";

    if(moduleName === "kalaichithiram") url = "http://127.0.0.1:5000/run_kalaichithiram";
    else if(["square","diamond","rectangle","kolamplayground"].includes(moduleName)) url = "http://127.0.0.1:5000/run_muggucanvas";
    else if(moduleName === "mandela") url = "http://127.0.0.1:5000/run_mandela";
    else if(["doremon","shinchan","pikachu" , "naruto" , "spongebob" , "batman"].includes(moduleName)) url = "http://127.0.0.1:5000/run_cartoon";
    else if(["krishna","hanuman","vinayagar"].includes(moduleName)) url = "http://127.0.0.1:5000/run_divine";
    else url = "http://127.0.0.1:5000/run_interweave";

    fetch(url, {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({ ...data, module: moduleName })  // Pass module in JSON
    })
    .then(res => res.json())
    .then(resp => alert(resp.message))
    .catch(err => console.error("Error:", err));
}
