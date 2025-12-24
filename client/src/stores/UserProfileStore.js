import { defineStore } from "pinia"
import { onBeforeMount, ref, watch, watchEffect } from "vue"
import axios from "axios";
import { useRouter } from "vue-router";

const useUserProfileStore = defineStore("UseProfileStore", () => {
    var is_auth = ref(false);
    var user_id = ref(null);
    var username = ref('');
    var role = ref();
    var name = ref('');
    var phone_number = ref('')
    var email = ref('')
    var verification_code = ref()
    var is_verificated = ref()
    
    var router = useRouter();

    onBeforeMount( async () => {
        try
        {
            const r = await axios.get("/api/user/info");

            is_auth.value = r.data.is_authenticated;
            user_id.value = r.data.id
            username.value = r.data.username;
            role.value = r.data.role;
            name.value = r.data.name;
            phone_number.value = r.data.phone_number;
            email.value = r.data.email;
            verification_code.value = r.data.verification_code;
            is_verificated.value = r.data.is_verificated;

        } catch(error)
        {
            console.error("Error fetching user info:", error);
            is_auth.value = false;
        }
        
    })

    watch(is_auth, (newValue) => {
        if (newValue == true)
        {
            console.log("Измененные значения: ");
            console.log(is_auth.value);
            console.log(username.value);
        }
    })

    async function login(user) {

        await axios.post("/api/user/login/", {
            ...user.value,
        });

        router.push("/");

        try
        {
            const r = await axios.get("/api/user/info");

            is_auth.value = r.data.is_authenticated;
            user_id.value = r.data.id
            username.value = r.data.username;
            role.value = r.data.role;
            name.value = r.data.name;
            phone_number.value = r.data.phone_number;
            email.value = r.data.email;
            verification_code.value = r.data.verification_code;
            is_verificated.value = r.data.is_verificated;

        } catch(error)
        {
            console.error("Error fetching user info:", error);
            is_auth.value = false;
        }
    }

    async function logout() {
        await axios.post("/api/user/logout/")
        
        is_auth.value = false
        user_id.value = 0
        username.value = ''
        role.value = null;
        name.value = '';
        phone_number.value = '';
        email.value = '';
        verification_code.value = '';
        is_verificated.value = null;

        router.push("/");
    }

    async function register(user) {
        try {
            await axios.post("/api/user/register/", {
                username: user.value.username,
                email: user.value.email,
                password: user.value.password,
                phoneNumber: user.value.phoneNumber, 
                name: user.value.name
            });

            router.push("/login");
        } catch (error) {
            console.error("Registration failed:", error);
            throw error;
        }
    }

    async function verify(code) {
        try {

            await axios.post("/api/user/verify/", {
                verification_code: code.value,
            });

        } catch (error) {
            console.error("Verification failed:", error);
            throw error;
        }
    }

    return {is_auth, user_id, username, role, name, phone_number, email, verification_code, is_verificated, login, logout, register, verify}
})
export default useUserProfileStore;