<script setup>
import HeaderView from '@/views/HeaderView.vue';
import FooterView from '@/views/FooterView.vue';
</script>
<template>
    <HeaderView/>
    <div class="container">
    <section class="row">
        <img src="/img/pictures/main-img.jpg" alt="main-img" class="main-img">
        <div class="main-content column">
            <h1>
                ИРКТЕХ
            </h1>
            <p class="medium-text main-content-text">
                Коллектив ООО «ИРКТЕХ» с 1998 года оказывает услуги в сфере монтажа инженерного оборудования на
                территории Иркутской области, а также в республики Бурятии.
            </p>

            <RouterLink to="/services">
                <div class="main-btn btn-style2">
                    <span class="medium-text">
                        Услуги
                    </span>
                </div>
            </RouterLink>
        </div>
    </section>

    <!-- ABOUT US -->

    <section>
        <h2>
            Важно для нас
        </h2>
        <div class="row about-us">
            <div class="frame">
                <h3>
                    Качество продукции
                </h3>
                <p>
                    Высокие стандарты качества материалов и технологий, чтобы обеспечить надежность и долговечность
                    систем.
                </p>
            </div>
            <div class="frame">
                <h3>
                    Надежность поставок
                </h3>
                <p>
                    Способность обеспечивать своевременные поставки материалов и оборудования.
                </p>
            </div>
            <div class="frame">
                <h3>
                    Соблюдение стандартов
                </h3>
                <p>
                    Соответствие национальным и международным стандартам и нормативам в области безопасности и экологии.
                </p>
            </div>
            <div class="frame">
                <h3>
                    Компетентность команды
                </h3>
                <p>
                    Высококвалифицированные специалисты, способные решать сложные задачи и обеспечивать техническую
                    поддержку.
                </p>
            </div>
        </div>
    </section>
    <section>
        <h2>Наши объекты</h2>
        <div class="allobjects">
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project1.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                ТРЦ «Сильвер МОЛЛ»
                            </h3>
                            <p>
                                Комплекс работ по монтажу инженерных систем в т.ч.: <br>- Монтаж систем вентиляции
                                крупнейшей подземной парковки в г. Иркутск;<br>- Монтаж системы отопления крупнейшего
                                административного здания в г. Иркутск;
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project2.png" alt="Проект 2" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                «Леруа Мерлен» (г. Иркутск)
                            </h3>
                            <p>
                                Комплекс работ по монтажу инженерных систем в т.ч.: <br>- Монтаж 500м тепловой сети, с
                                системой оперативного дистанционного контроля состояния тепловой изоляции;
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project3.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">

                            <h3 class="back-content-heading">
                                «Башня Небо»
                            </h3>
                            <p>
                                Комплекс работ по монтажу инженерных систем в т.ч. <br>- Монтаж систем вентиляции в
                                самом
                                высоком здании г. Иркутск;
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project4.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                ЖК «Стрижи сити»
                            </h3>
                            <p>
                                Комплекс работ по монтажу инженерных систем в т.ч.: <br>- Внутренние системы отопления,
                                водопровода и канализации
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project5.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                ЖК «Премьер»
                            </h3>
                            <p>
                                Полный комплекс работ по монтажу инженерных систем разделов ОВ/ВК
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project6.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                ЖК «Золотой ключ»
                            </h3>
                            <p>
                                Полный комплекс работ по монтажу инженерных систем разделов ОВ/ВК
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project7.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                ТЦ «Цветной парк» <br>(на ул. Байкальской)
                            </h3>
                            <p>
                                Полный комплекс работ по монтажу инженерных систем разделов ОВ/ВК
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project8.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                ТЦ «Цветной парк» <br>(на ул. Дзержинского)
                            </h3>
                            <p>
                                Полный комплекс работ по монтажу инженерных систем разделов ОВ/ВК
                            </p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="object-card">
                <div class="object-content">
                    <div class="card__front">
                        <img src="/img/pictures/project9.png" alt="Проект 1" class="object-img">
                    </div>
                    <div class="card__back">
                        <div class="back-content">
                            <h3 class="back-content-heading">
                                «Космическая школа» <br>в п. Молодёжный
                            </h3>
                            <p>
                                Комплекс работ по монтажу инженерных систем разделов ВК и монтаж системы отопления
                                + монтаж инженерных систем в школах аналогичного проекта на 1275 мест
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
</div>
    <FooterView/>
    <router-view/>

</template>

<style scoped>
    * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

.container {
    margin: 0 auto;
    width: 1280px;
    /* background-color: #F4F4F4; */
}

h1,
h2 {
    font-size: 44px;
    color: #FFFFFF;
}

h2 {
    color: #222222;
}

a {
    text-decoration: none;
    color: #222222;
}

.column {
    display: flex;
    flex-direction: column;
}

.row {
    display: flex;
    flex-direction: row;
}

.big-text {
    font-size: 24px;
}

.medium-text {
    font-size: 20px;
}

.small-text {
    font-size: 12px;
}

section {
    margin-bottom: 140px;
}

.main-img {
    width: 1280px;
    height: 610px;
    position: absolute;
    border-radius: 30px;
}

.main-content {
    padding: 10px 30px;
    position: relative;

    width: 300px;
    height: 610px;
    left: 150px;
    border-radius: 64px 0px 64px 0px;
    padding-top: 5%;
    gap: 5%;

    border: 3px solid #F4F4F4;
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
}

.main-content-text {
    color: #FFFFFF;
    line-height: 140%;
    text-align: justify;
}


.main-btn {
    line-height: 50px;
    height: 50px;
    text-align: center;
    width: 250px;
    cursor: pointer;
    margin-top: 100px;
}

.btn-style2 {
    color: #222222;
    transition: all 0.5s;
    position: relative;
}

.btn-style2 span {
    z-index: 2;
    display: block;
    position: absolute;
    width: 100%;
    height: 100%;
}

.btn-style2::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: 1;
    transition: all 0.5s;
    border: 1px solid rgba(255, 255, 255, 0.3);
    background-color: rgba(255, 255, 255, 0.2);
}

.btn-style2::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: 1;
    transition: all 0.5s;
    border: 1px solid rgba(255, 255, 255, 0.3);
    background-color: rgba(255, 255, 255, 0.2);
}

.btn-style2:hover::before {
    transform: rotate(-45deg);
    background-color: rgba(255, 255, 255, 0.1);
}

.btn-style2:hover::after {
    transform: rotate(45deg);
    background-color: rgba(255, 255, 255, 0.1);
}

.about-us {
    justify-content: space-between;
    margin-top: 40px;
}

h3 {
    font-size: 20px;
    line-height: 24px;
    margin: 0px 0px 20px 0px;
}

.frame {
    width: 285px;
    border-radius: 25px;
    background-color: #FFFFFF;
    padding: 30px 20px;
}

.allobjects {
    display: flex;
    flex-wrap: wrap;
    gap: 40px;
    margin-top: 40px;
}

.object-card {
    width: 400px;
    height: 300px;
    perspective: 1000px;
}

.object-content {
    position: relative;
    width: 100%;
    height: 100%;
    transition: transform 0.6s;
    transform-style: preserve-3d;
}

.object-card:hover .object-content {
    transform: rotateY(180deg);
}

.card__front,
.card__back {
    position: absolute;
    width: 100%;
    height: 100%;
    backface-visibility: hidden;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.card__back {
    background: #ffffff;
    transform: rotateY(180deg);
    display: flex;
    padding: 20px;
    box-sizing: border-box;
    display: flex;
    justify-content: center;
    text-align: start;
}

.back-content {
    color: #333;
    font-size: 18px;
}

.back-content-heading {
    text-align: center;
}

.object-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}
</style>