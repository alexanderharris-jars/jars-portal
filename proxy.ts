import { withAuth } from "next-auth/middleware";

export default withAuth({
  callbacks: {
    authorized: ({ token }) => !!token,
  },
});

export const config = {
  matcher: [
    /*
     * Match all paths except for:
     * 1. /api/auth (NextAuth internal routes)
     * 2. /_next (Next.js internals)
     * 3. /fonts, /images, etc. (static assets)
     */
    "/((?!api/auth|_next|favicon.ico).*)",
  ],
};