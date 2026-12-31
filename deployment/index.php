<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="/assets/css/base.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap-icons/1.13.2/font/bootstrap-icons.css">
    <title>BetaRealm</title>
</head>
<body>
    
    <header>
        <div class="flex" style="gap: 20px;">
            <h1><span class="green">Beta</span>Realm</h1>
            <img src="/assets/image/minecraft-logo.png" alt="minecraft-logo" id="header-minecraft-logo">
        </div>
        <div style="margin-top: 20px; margin-right: 50px;">
            <button class="header-button h-home-btn active" onclick="javascript:loadContent('h-home-btn',0)">خانه</button>
            <button class="header-button h-terms-btn" onclick="javascript:loadContent('h-terms-btn')">قوانین و مقررات</button>
            <button class="header-button h-support-btn" onclick="javascript:loadContent('h-support-btn')">پشتیبانی</button>
            <button class="header-button h-login-btn" onclick="javascript:loadContent('h-login-btn',1)">ورود</button>
        </div>
        <div style="margin-top: 23px;">
            <input type="search" id="search-input" placeholder="جست و جو در فروشگاه...">
            <button id="cart-button"><i class="bi bi-cart"></i></button>
        </div>
    </header>
    
    <!--  -->

    <main id="main"></main>

    <script src="/assets/js/app.js"></script>

</body>
</html>