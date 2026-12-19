package com.example.service;

import com.example.model.Order;
import com.example.repo.*;

public class OrderService {
    private final OrderRepo repo = new OrderRepo();

    public Order place(String id, double total) {
        Order order = new Order(id, total);
        repo.save(order);
        return order;
    }
}
