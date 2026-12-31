var state = 0;

let mainpage_codeblock = `<div class="middle-box">
        <div class="middle-inner-box">
            <div dir="ltr">
                <h2><span class="green">Beta</span> Realm</h2>
                <p dir="rtl">بهترین تجربه خرید در دنیای Minecraft</p>
                <br>
                <div>
                    <button class="middle-box-golden-button"><i class="bi bi-cart"></i> مشاهده سبد خرید</button>
                    <button class="middle-box-blue-button">مشاهده تمامی مصحولات</button>
                </div>
            </div>
        </div>
    </div>

    <div class="down-box">
        <div class="down-box-upper-line">
            <h3><span id="down-box-upper-text"><img id="down-box-crown-image" src="/assets/image/crown.png" alt="crown-image"> مهم ترین محصولات</span></h3>
            <div id="down-box-upper-line"></div>
        </div><br>
        <div>
        </div>
    </div>`;
let loginpage_codeblock = `<div class="login-box">
        <h2>ورود | ثبت نام</h2>
        <form method="post" action="/api/login">
            <input name="username" >
        </form>
    </div>`
let main = document.getElementById('main');



function loadContent(target_onclick_name, new_state) {
    let active_btn = document.getElementsByClassName('active')[0];
    active_btn.classList = `header-button ${active_btn.className.split(' ')[1]}`;
    document.getElementsByClassName(target_onclick_name)[0].classList = `header-button ${target_onclick_name} active`;
    setState(new_state);
    renderByState();
};
function renderByState() {
    if (state===0) {
        main.innerHTML = mainpage_codeblock;
    } else if (state===1) {
        main.innerHTML = loginpage_codeblock;
    };
};
function setState(new_state) { state = new_state; };

renderByState();