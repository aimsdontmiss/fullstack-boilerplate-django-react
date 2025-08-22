import axios from 'axios';
import { API_URL } from '../config';


const userApi = axios.create({
    baseURL: API_URL
})

export const listUser = async () => {
    const response = await userApi.get("user-list/")
    return response.data
}

export const detailUser = async ({ user_id }) => {
    const response = await userApi.get(`user-detail/${user_id}/`)
    return response.data
}

export const addUser = async (user) => {
    return await userApi.post("user-create/", user)
}

export const updateUser = async (user) => {
    return await userApi.patch(`user-update/${user.id}/`, user)
}

export const deleteUser = async ({ id }) => {
    return await userApi.delete(`user-delete/${id}/`, id)
}


export const loginUser = async (user) => {
    return await userApi.post("token/", user)
}

export const getYT = async ()
export default userApi;