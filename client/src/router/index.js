import { createRouter, createWebHistory } from 'vue-router'
import MainView from '@/views/MainView.vue'
import ProfileView from '@/views/ProfileView.vue'
import CartView from '@/views/CartView.vue'
import LoginView from '@/views/LoginView.vue'
import Register from '@/views/Register.vue'
import VentsView from '@/views/VentsView.vue'
import ServicesView from '@/views/ServicesView.vue'
import OrdersView from '@/views/OrdersView.vue'
import App from '@/App.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      name: "MainView",
      component: MainView
    },
    {
      path: "/profile",
      name: "ProfileView",
      component: ProfileView
    },
    {
      path: "/cart",
      name: "CartView",
      component: CartView
    },
    {
      path: "/register", 
      name: "Register", 
      component: Register
    }, 
    {
      path: "/login", 
      name: "LoginView", 
      component: LoginView
    },
    {
      path: "/vents", 
      name: "VentsView", 
      component: VentsView
    },
    {
      path: "/services", 
      name: "ServicesView", 
      component: ServicesView
    },
    {
      path: "/orders", 
      name: "OrdersView", 
      component: OrdersView
    },
  ],
})

export default router
