package com.example;

import com.example.service.OrderService;
import com.example.model.Order;

public class Main {
    public static void main(String[] args) {
        OrderService service = new OrderService();
        Order order = service.place("A-1", 42.0);
        System.out.println(order.id);
    }
}
