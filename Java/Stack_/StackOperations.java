//package Java.Stack_;

import java.util.*;

public class StackOperations {

    public static void main(String[] args) {
        Stack<Integer> s = new Stack<>();
        s.push(10);
        s.push(9);
        s.push(8);
        s.push(7);
        s.push(6);
        s.push(5);

        // System.out.println(s.pop());
        // System.out.println(s.pop());
        // System.out.println(s.pop());
        // System.out.println(s.pop());
        // System.out.println(s.pop());
        // System.out.println(s.pop());
        Queue<Integer> q = new LinkedList<>();
        q.add(3);
        q.add(6);
        q.add(5);
        q.add(19);
        q.add(1);

        System.out.println(q.remove());
        System.out.println(q.remove());
        System.out.println(q.remove());
        System.out.println(q.remove());

        Deque<Integer> deque = new ArrayDeque<>();
        deque.add(10);
        deque.add(15);
        deque.addLast(50);
        deque.addLast(45);

    }

}
