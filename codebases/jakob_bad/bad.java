/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package good.and.bad;

import java.util.*;

/**
 *
 * @author Jakob
 */
public class bad {
    public static <Q extends Comparable<? super Q>> List<Q> z(List<Q> l) {
        if (l == null) {
            return null;
        } else {
            if (l.size() <= 1) {
                return l;
            } else {
                int h = (int) Math.floor(l.size() / 2.0);

                List<Q> a = new ArrayList<>();
                List<Q> b = new ArrayList<>();

                for (int i = 0; i < l.size(); i++) {
                    if (i < h) {
                        a.add(l.get(i));
                    } else {
                        b.add(l.get(i));
                    }
                }

                List<Q> aa;
                List<Q> bb;

                if (a.size() > 1) {
                    aa = z(a);
                } else {
                    aa = a;
                }

                if (b.size() > 1) {
                    bb = z(b);
                } else {
                    bb = b;
                }

                return y(aa, bb);
            }
        }
    }

    private static <Q extends Comparable<? super Q>> List<Q> y(List<Q> l1, List<Q> l2) {
        List<Q> r = new ArrayList<Q>();

        int i = 0;
        int j = 0;

        while (true) {
            if (i >= l1.size() && j >= l2.size()) {
                break;
            } else {
                if (i >= l1.size()) {
                    r.add(l2.get(j));
                    j++;
                } else {
                    if (j >= l2.size()) {
                        r.add(l1.get(i));
                        i++;
                    } else {
                        Q e1 = l1.get(i);
                        Q e2 = l2.get(j);

                        int c;
                        if (e1 == null && e2 == null) {
                            c = 0;
                        } else if (e1 == null) {
                            c = -1;
                        } else if (e2 == null) {
                            c = 1;
                        } else {
                            c = e1.compareTo(e2);
                        }

                        if (c <= 0) {
                            r.add(e1);
                            i = i + 1;
                        } else {
                            r.add(e2);
                            j = j + 1;
                        }
                    }
                }
            }
        }

        return r;
    }
}
