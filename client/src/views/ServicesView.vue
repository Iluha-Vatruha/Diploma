<script setup>
import HeaderView from '@/views/HeaderView.vue';
import FooterView from '@/views/FooterView.vue';
</script>
<template>
    <HeaderView/>
    <section>
        <div class="column text-center">
            <h1>
                Инженерное обеспечение
            </h1>
            <p class="big-text">
                Комплексные решения для инженерных систем любой сложности
            </p>
        </div>

        <div class="wrap">
            <div class="engsup column">
                <div class="engsup-block ">
                    <img src="/img/icone/lightning-fill.svg" alt="lightning-fill" class="engsup-img">
                </div>
                <div class="engsup-content column">
                    <h3>Прокладка наружных тепловых сетей</h3>
                    <p>
                        Процесс укладки трубопроводов, которые используются для транспортировки тепловой энергии от
                        источника (например, котельной) к потребителям (зданиям, сооружениям и т. д.).
                    </p>
                </div>
            </div>
            <div class="engsup column">
                <div class="engsup-block ">
                    <img src="/img/icone/con-drill.svg" alt="lightning-fill" class="engsup-img">
                </div>
                <div class="engsup-content column">
                    <h3>Технология алмазного бурения</h3>
                    <p>
                        Технология алмазного бурения подходит для таких прочных материалов, как бетон, монолит, кирпич и
                        других материалов.
                    </p>
                </div>
            </div>
            <div class="engsup column">
                <div class="engsup-block ">
                    <img src="/img/icone/building-2.svg" alt="lightning-fill" class="engsup-img">
                </div>
                <div class="engsup-content column">
                    <h3>Проектирование и монтаж внутренних систем</h3>
                    <p>
                        Проектирование и монтаж внутренних инженерных систем относится к процессу разработки и установки
                        различных инженерных систем внутри зданий, сооружений или помещений.
                    </p>
                </div>
            </div>
            <div class="engsup column">
                <div class="engsup-block ">
                    <img src="/img/icone/truck.svg" alt="lightning-fill" class="engsup-img">
                </div>
                <div class="engsup-content column">
                    <h3>Техника и спецтранспорт</h3>
                    <p>
                        Предоставляем услуги использования бортового полуприцепа, кран-борт, автовышка.
                    </p>
                </div>
            </div>
        </div>
    </section>

    <section>
        <div class="column text-center">
            <h1>
                Услуги производственной базы

            </h1>
            <p class="big-text">
                Собственное производство металлоконструкций и инженерного оборудования

            </p>
            <img src="/img/pictures/machine.jpg" alt="machine" class="machine-img">
        </div>

        <div class="services-grid">
            <!-- Ряд 1 -->
            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/wind.svg   " alt="Изготовление воздуховодов">
                </div>
                <h3>
                    Изготовление воздуховодов
                </h3>
                <p>
                    Квадратного/ круглого сечения и фасонных части к ним
                </p>
            </div>

            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/propeller-4.svg" alt="Водоснабжение">
                </div>
                <h3>
                    Вентиляционные системы
                </h3>
                <p>
                    Изготовление вентиляционных зонтов, дефлекторов, оголовков вентиляционных шахт
                </p>
            </div>

            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/water.svg" alt="Отопление">
                </div>
                <h3>
                    Водосточные системы
                </h3>
                <p>
                    Изготовление водосточных систем, отливов, фасонных частей, по чертежам Заказчика
                </p>
            </div>

            <!-- Ряд 2 -->
            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/cogwheel.svg" alt="Вентиляция">
                </div>
                <h3>
                    Узлы ввода тепловых сетей
                </h3>
                <p>
                    Изготовление узлов ввода, скользящих опор, элементов неподвижных опор тепловых сетей
                </p>
            </div>

            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/box.svg" alt="Газоснабжение">
                </div>
                <h3>
                    Стальные ёмкости
                </h3>
                <p>
                    Изготовление стальных ёмкостей, жироуловителей, грязевиков, трубных регистров
                </p>
            </div>

            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/temperature.svg" alt="Видеонаблюдение">
                </div>
                <h3>
                    Тепловые пункты
                </h3>
                <p>
                    Укрупнённая сборка узлов тепловых пунктов, а также изготовление блочных тепловых пунктов по заданию
                    Заказчика
                </p>
            </div>

            <!-- Ряд 3 -->
            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/statistics-speed.svg" alt="Автоматизация">
                </div>
                <h3>Водомерные узлы</h3>
                <p>Изготовление водомерных узлов, насосных станций, по техническому заданию Заказчика</p>
            </div>

            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/grid-alt.svg" alt="Бурение">
                </div>
                <h3>
                    Каркасы и стойки
                </h3>
                <p>
                    Изготовление каркасов, стоек
                </p>
            </div>

            <div class="service-card">
                <div class="service-icon">
                    <img src="/img/icone/wrench.svg" alt="Спецтехника">
                </div>
                <h3>
                    Детали из металла
                </h3>
                <p>
                    Изготовление деталей из металла по заявке Заказчика
                </p>
            </div>
        </div>
    </section>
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

body {
    margin: 0 auto;
    width: 1280px;
    background-color: #F4F4F4;
}

h1,
h2 {
    font-size: 44px;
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
.wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 40px;
    justify-content: center;
}

.engsup {
    display: flex;
    background-color: #FFF;
    border-radius: 10px;
    width: 565px;
    height: 230px;
    padding: 24px;
    transition: all 0.3s ease;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.engsup:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
}

.engsup-block {
    align-items: center;
    justify-content: center;
    padding: 12px;
    width: 48px;
    height: 48px;
    border-radius: 10px;
    background-color: #FF8833;
    margin-bottom: 10px;
    transition: all 0.3s ease;
}

.engsup:hover .engsup-block {
    transform: translateY(-3px);
    box-shadow: 0 4px 8px rgba(255, 136, 51, 0.3);
}

.engsup-img {
    width: 24px;
    transition: all 0.3s ease;
    filter: brightness(0) invert(1);
}

.engsup:hover .engsup-img {
    transform: scale(1.1);
}

.engsup-content {
    display: flex;
    gap: 15px;
}

.text-center {
    display: flex;
    align-items: center;
    justify-content: center;
}
.machine-img{
    margin-top: 30px;
    width: 1180px;
    height: 290px;
    border-radius: 30px;
    box-shadow: #222222 3px;
}


.wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 50px;
    justify-content: center;
    margin-top: 30px;
}

.services-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    max-width: 1200px;
    margin: 30px auto;
    padding: 0 15px;
}

.service-card {
    background: #fff;
    border-radius: 8px;
    padding: 15px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    transition: all 0.3s ease;
    height: 100%;
    display: flex;
    flex-direction: column;
}

.service-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.service-icon {
    width: 36px;
    height: 36px;
    background: #FF8833;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 12px;
    transition: all 0.3s ease;
}

.service-card:hover .service-icon {
    transform: scale(1.1);
    box-shadow: 0 3px 6px rgba(255, 136, 51, 0.3);
}

.service-icon img {
    width: 20px;
    height: 20px;
    filter: brightness(0) invert(1);
}

.service-card h3 {
    font-size: 18px;
    margin: 0 0 8px 0;
    color: #333;
}

.service-card p {
    font-size: 16px;
    color: #666;
    line-height: 1.4;
    margin: 0;
}

</style>