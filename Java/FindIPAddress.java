
import java.net.*;

public class FindIPAddress {
    public static void main(String[] args) {
        try {
            InetAddress myIP = InetAddress.getLocalHost();
            System.out.println("Host Name: " + myIP.getHostName());
            System.out.println("IP Address: " + myIP.getHostAddress());
        } catch (UnknownHostException e) {
            System.out.println("Unable to find IP address of the system.");
            e.printStackTrace();
        }
    }
}
