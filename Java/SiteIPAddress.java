
import java.net.*;

public class SiteIPAddress {

    public static void main(String[] args) {
        try {
            String siteName = "www.google.com";
            InetAddress siteIP = InetAddress.getByName(siteName);

            System.out.println("Website: " + siteName);
            System.out.println("IP Address: " + siteIP.getHostAddress());
        } catch (UnknownHostException e) {
            System.out.println("Unable to find IP address for the given site.");
            e.printStackTrace();
        }
    }
}
